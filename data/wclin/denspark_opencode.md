# wclin/denspark_opencode

## Resumen

Denspark_opencode es una variante de DenSpark2, un derivado del modelo base Qwen4-35B-A3B publicado por el usuario wclin. Se distribuye como un único archivo GGUF cuantizado en Q4_K (formato `qwen4exp`) con una arquitectura Mixture-of-Experts (MoE) de 256 expertos por bloque (8 activos más un experto compartido), 41 bloques y atención híbrida que combina Gated-DeltaNet con atención completa cada 4 capas. El modelo está diseñado para cargarse directamente en llama.cpp con la plantilla de chat Jinja integrada.

La característica principal de esta variante es que "incrusta" cuatro adaptadores LoRA sobre el modelo base cuantizado: corrección del chino tradicional (LPFchan v3.2), refuerzo de tool calling orientado a agentes de código (Pi-Agent v4), corrección de fuga entre idiomas (Langleak v1.0) y un adaptador de estilo de salida OpenCode Harness. La cuarta LoRA sustituye a la variante Pi-Adapted de DenSpark2, lo que convierte a este modelo en una alternativa, no en una actualización incremental. Es relevante ahora porque permite disponer de un modelo MoE multimodal con contexto declarado de 1.048.576 tokens y un único fichero cargable en herramientas como llama.cpp, oMLX o Splash, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4exp): 41 bloques, 256 expertos (8 activos) + experto compartido, atencion hibrida Gated-DeltaNet + atencion completa cada 4 capas, indice disperso top_k=2048, Hyper-Connection, cabecera MTP borrador de 1 capa |
| Parametros totales | 56.376.690.560 |
| Parametros activos | no disponible (el nombre del base indica 35B-A3B, pero no se detalla el numero exacto de parametros activos) |
| Longitud de contexto | 1.048.576 tokens declarados; el autor recomienda configurar 650.000 para evitar contaminacion con el caracter "面" en salidas en chino tradicional |
| Tipos de cuantizacion | Q4_K (GGUF `file_type=15`) con calibracion imatrix de Unsloth (UD-Q4_K_M) |
| Idiomas soportados | no disponibles en metadatos; la model card menciona chino tradicional, correccion de mezcla chino simplificado/tradicional y reparacion de fugas entre idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Denspark_opencode.gguf`, 35.184.586.816 bytes, ~32,8 GiB; 912 tensores) + codificador visual separado `mmproj-F16.gguf` (899.283.200 bytes, ~858 MiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `qwen4exp` del base Qwen4-35B-A3B, un transformer Mixture-of-Experts con 41 bloques, 256 expertos por bloque (8 activos mas un experto compartido) y mecanismo de atencion hibrida: capas Gated-DeltaNet intercaladas con atencion completa cada 4 capas, un indexador disperso con top_k=2048, conexiones Hyper-Connection y una cabecera de decodificacion especulativa MTP de 1 capa. La cuantizacion Q4_K emplea una imatrix de Unsloth para preservar precision en la salida.

Sobre ese base cuantizado se aplican cuatro LoRA de forma secuencial. La primera (LPFchan v3.2) actua solo sobre `output.weight` para corregir la mezcla de chino simplificado y tradicional. La segunda (Pi-Agent v4) cubre capas de atencion, Gated-DeltaNet y MLP del experto compartido, reforzando el tool calling para agentes de codigo. La tercera (Langleak v1.0) corrige fugas entre idiomas sobre 130 tensores. La cuarta, sustituida respecto a DenSpark2, es OpenCode Harness Adapter y actua sobre 40 tensores de atencion (capas 3/7/11/15/19/23/27/31/35/39 × q/k/v/o). No se documentan volúmenes de tokens de entrenamiento, composicion del dataset ni procesos de RLHF o DPO. El comportamiento de razonamiento (etiquetas think) se conserva al 100 % segun los datos del autor (10/10 casos).

## Capacidades

- Generacion de texto conversacional en el estilo de salida definido por el adaptador OpenCode Harness.
- Razonamiento con etiquetas think, con comportamiento preservado al 100 % respecto al base.
- Tool calling y function calling reforzado para agentes de programacion (adaptador Pi-Agent v4).
- Capacidades multimodales nativas de texto, imagen y video teoricamente, siempre que se cargue el archivo `mmproj-F16.gguf` junto con el modelo principal.
- Correccion especifica de chino tradicional (evita mezcla con simplificado) y de fugas entre idiomas.
- Contexto muy largo (hasta 1.048.576 tokens declarados).
- Compatibilidad con endpoints compatibles (tag `endpoints_compatible`) y plantilla de chat Jinja integrada de ~11,6 KB aplicable con `llama.cpp --jinja`.

## Casos de uso

- Agentes de programacion autónomos: gracias al adaptador Pi-Agent v4 y a la salida orientada a OpenCode, el modelo puede actuar como backend de un agente de código que edita archivos, ejecuta comandos y encadena tool calls multi-paso en pipelines de CI/CD o asistentes de IDE.
- Atencion al cliente multilingüe en chino tradicional: los adaptadores LPFchan y Langleak reducen las mezclas simplificado/tradicional y las fugas de idioma, lo que mejora la consistencia de respuestas en conversaciones multi-turno largas.
- Analisis de documentacion tecnica extensa: el contexto declarado de 1.048.576 tokens (recomendado 650.000 para funcionamiento estable) permite ingerir bases de codigo o manuales completos en una sola peticion.
- Revision de codigo asistida con llamadas a herramientas: el modelo puede invocar linters, ejecutar pruebas y devolver parches en un ciclo de razonamiento si se sirve con un runtime compatible con tool calling.
- Despliegue en local con llama.cpp: el formato GGUF único y la plantilla Jinja integrada permiten levantar `llama-server --jinja` en estaciones de trabajo sin necesidad de GPU de datacenter.
- Integracion multimodal en flujos de documentacion: con `mmproj-F16.gguf` cargado, el modelo puede describir imagenes o capturas en pipelines de soporte o catalogacion (requiere verificacion manual, el autor no ha auditado esta parte).
- Experimentacion de estilos de salida: al ser una variante de DenSpark2 con la cuarta LoRA cambiada, permite comparar el estilo OpenCode frente al estilo Pi sin cambiar el resto del stack.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos reportados por el autor son: preservacion del comportamiento de razonamiento al 100 % (10/10 casos con etiquetas think), cobertura byte a byte de la correccion de chino tradicional en LPFchan, y la expectativa de que el adaptador opencode-adapted se comporte de forma similar a pi-adapted pero con estilo de salida distinto. El autor indica que la evaluacion visual no se ha auditado automaticamente y recomienda validarla manualmente.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo principal pesa ~32,8 GiB más ~858 MiB del proyector visual; en Q4_K se necesita al menos ~34-36 GiB de memoria para cargar la totalidad de los pesos, más espacio para la cache KV, que crece con la longitud de contexto (a 650.000 tokens la cache es el cuello de botella principal).
- GPU recomendadas: H100 80 GB (un solo dispositivo para contexto amplio), A100 80 GB, o configuraciones multi-GPU con 2 × RTX 4090 24 GB en capas Repartidas.
- Cabida en GPU de consumo: una RTX 4090 de 24 GB no puede alojar el modelo completo en RAM de video; se puede ejecutar con descarga parcial a RAM del sistema o en configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp (recomendado por el autor, con `--jinja`), `llama-server` para servicio HTTP, oMLX y Splash (requieren liberar memoria Metal antes de cargar el modelo).
- Latencia y throughput estimados: no disponibles. El autor no publica cifras de tokens por segundo.
- Parametros de muestreo recomendados: temperatura 1,0 (prohibido greedy), top_k 20, top_p 0,95, presence_penalty 0,0.

## Comparativa con modelos similares

| Modelo | Arquitectura y parametros | Contexto | Diferencia clave | Licencia | Estado de benchmarks |
|---|---|---|---|---|---|
| wclin/denspark_opencode (este) | MoE Qwen4 35B-A3B, 4 LoRA (opencode-adapted) | 1.048.576 declarado (650.000 recomendado) | Estilo de salida OpenCode | Apache 2.0 | Sin benchmarks propios; hereda notas del base |
| wclin/DenSpark2 | MoE Qwen4 35B-A3B, 4 LoRA (pi-adapted) | no disponible (misma base) | Estilo de salida Pi; mismas tres primeras LoRA | Apache 2.0 | Completado por el autor (según la model card) |
| unsloth/Qwen4-35B-A3B-GGUF | MoE Qwen4 35B-A3B en GGUF UD-Q4_K_M | no disponible | Modelo base sin adaptadores | Apache 2.0 | no disponible |
| harness-hub/Qwen4-35B-A3B-opencode-adapted-GGUF | MoE Qwen4 35B-A3B con LoRA OpenCode | no disponible | Solo el adaptador OpenCode, sin las otras tres LoRA | Apache 2.0 | no disponible |

## Limitaciones y advertencias

- Alucinaciones: el autor no documenta evaluaciones especificas; un derivado de Qwen4 de ~35B activos mantiene los riesgos habituales de generacion factual.
- Estabilidad en contexto largo: el autor recomienda limitar la longitud a 650.000 tokens y advierte de que con contextos demasiado largos pueden aparecer contaminaciones con el caracter "面" en chino tradicional.
- Muestreo: no usar decodificacion greedy y no aplicar presence_penalty alto; segun el autor, esto induce mezcla de chino simplificado y tradicional.
- Capacidades visuales: el proyector `mmproj-F16.gguf` está incluido, pero el propio autor aclara que la parte visual no se ha verificado en su bateria automatizada; debe validarse manualmente antes de uso en produccion.
- Compatibilidad entre adaptadores: la cuarta LoRA (opencode-adapted) ocupa exactamente los mismos 40 tensores de atencion que pi-adapted en DenSpark2 y, por tanto, ambos adaptadores son mutuamente excluyentes: no se pueden combinar.
- Licencia: Apache 2.0 declara compatibilidad comercial según el propio autor; no obstante, conviene revisar las licencias de cada componente (base Qwen4, LoRA de terceros) porque el documento solo afirma que las cinco licencias son Apache 2.0 sin aportar los textos originales.
- Idiomas: los metadatos del Hub listan "no disponibles"; el soporte multilingue se infiere de los adaptadores de correccion pero no está documentado formalmente.
- Modelo derivado y no oficial: no existe respaldo de la organizacion oficial de Qwen4 para el modelo base `Qwen4-35B-A3B` en la informacion proporcionada; la reproducibilidad depende de los enlaces a LoRA y al base indicados por el autor.
- Metadatos: la pipeline del Hub aparece como "no disponible", y las descargas son 606 con 0 likes en la fecha de la ficha, lo que indica menor validacion comunitaria hasta ahora.

## Enlaces

- Hugging Face: https://huggingface.co/wclin/denspark_opencode
- Variante relacionada DenSpark2: https://huggingface.co/wclin/DenSpark2
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- LoRA LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- LoRA Pi-Agent: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- LoRA Langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA OpenCode Harness Adapter: https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted-GGUF
