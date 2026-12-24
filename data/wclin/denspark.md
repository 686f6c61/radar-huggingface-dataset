# wclin/DenSpark

## Resumen

DenSpark es un GGUF derivado de Qwen/Qwen4-35B-A3B, un modelo multimodal (texto e imagen) de arquitectura MoE con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token. Lo publica el usuario wclin el 15 de diciembre de 2026 y lo actualiza el 23 de diciembre del mismo ano; el repositorio acumula 1.653 descargas y 36,1 GB de tamano. Es un "bake" de tres LoRA (correccion de chino tradicional, refuerzo de tool calling orientado a agentes y correccion de fugas de idioma) aplicado sobre la cuantizacion Unsloth UD-Q4_K_M del modelo base.

El objetivo practico es entregar un unico archivo GGUF listo para llama.cpp con ventana declarada de 1.048.576 tokens, plantilla de chat Jinja integrada, y un `mmproj-F16.gguf` separado de 858 MiB que aporta la vision. El interes inmediato para desarrolladores es disponer de un MoE cuantizado en Q4_K que cabe en equipos de gama alta de consumo (33 GiB de pesos) y que incorpora ajustes especificos para razonamiento eficiente en tokens, tool calling y chino tradicional.

El propio autor advierte que en la version actual la parte de pensamiento aparece desactivada en ciertos casos, de modo que el razonamiento estructurado puede quedar incompleto y desaconseja tareas de diseno de largo alcance; anuncia una version DenSpark2 publicada el 23 de diciembre de 2026 que corrige el problema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp`: 41 bloques MoE con 256 expertos (8 activos) + experto compartido, atencion hibrida (Gated-DeltaNet + atencion completa cada 4 capas), indexer disperso top_k=2048, Hyper-Connection y cabeza MTP de 1 capa |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el autor declara el modelo base como 35B-A3B |
| Parametros activos | 8 de 256 expertos por token, mas experto compartido (cifra exacta no disponible) |
| Longitud de contexto | 1.048.576 tokens declarados |
| Tipos de cuantizacion | Q4_K (GGUF `file_type=15`), calibrada con imatrix de Unsloth (632 entradas / 93 chunks); mmproj en F16 |
| Idiomas soportados | No disponible en metadatos; el autor enfatiza reparacion de chino tradicional y correccion de fugas de idioma hacia el ingles |
| Licencia | Apache-2.0 (los cuatro componentes, incluido el modelo base) |
| Formato de pesos | GGUF (`DenSpark.gguf`, 35.184.586.816 bytes / ~32,8 GiB) mas `mmproj-F16.gguf` (858 MiB) |

Otros datos: 912 tensores, sin claves KV `split.*`, plantilla de chat Jinja de ~11,6 KB compatible con `llama.cpp --jinja`, y muestreo recomendado temp=1.0, top_k=20, top_p=0.95.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `qwen4exp` del base Qwen4-35B-A3B: una mezcla de expertos de grano fino con 256 expertos y 8 activos por token, mas un experto compartido. La atencion es hibrida, combinando capas Gated-DeltaNet (estado recurrente eficiente) con atencion completa cada cuatro capas, e incorpora un indexer disperso con top_k=2048 para reducir coste en contextos largos. Sobre esa base se anaden Hyper-Connection y una cabeza MTP de una capa pensada para decodificacion especulativa. La pipeline declarada es `image-text-to-text`, con codificador visual publicado aparte en `mmproj-F16.gguf`, diseno habitual de los GGUF de Qwen4.

DenSpark no se entrena desde cero: es un bake de tres LoRA aplicados sobre la cuantizacion `UD-Q4_K_M` de Unsloth. La LoRA A (LPFchan Multilingual-Fix v3.2, rank 37) solo modifica `output.weight` para reducir la mezcla de chino simplificado y tradicional; la LoRA B (Pi-Agent v4) refuerza el tool calling actuando sobre atencion, Gated-DeltaNet y MLP del experto compartido; y la LoRA C (Baguvics langleak-fix v1.0) ajusta 130 tensores para corregir fugas de idioma. No se documentan el volumen de tokens adicionales, la composicion del conjunto de datos ni si hubo RLHF o DPO. Si se documentan validaciones: distribucion de tipos de tensor identica al base, 8 de 8 exito en una bateria de 4 sondas con las variantes anterior y nueva, revision manual de convergencia factual en chino tradicional, y pruebas sin validar todavia de tasa de mezcla de chinos, tool calling y revision por terceros del conjunto de las tres LoRA.

## Capacidades

- Generacion de texto y razonamiento con etiquetas think en la plantilla de chat, ademas de modo de pensamiento eficiente en tokens segun las etiquetas declaradas.
- Soporte multimodal nativo (texto e imagen, y entrada de video segun el autor), siempre que se cargue `mmproj-F16.gguf` junto al modelo principal.
- Tool calling y function calling reforzados mediante la LoRA Pi-Agent, orientados a uso agente.
- Razonamiento multi-paso y uso en entornos agenticos de terminal, con la etiqueta `terminal-bench` entre las declaradas.
- Manejo reforzado de chino tradicional, con reduccion de mezcla simplificado/tradicional y correccion de fugas de idioma.
- Contexto largo de hasta 1.048.576 tokens declarados, con indexado disperso para eficiencia.
- Decodificacion especulativa potencial mediante la cabeza MTP de una capa incluida en la arquitectura.
- Ventana conversacional multirreno mediante plantilla Jinja integrada.

## Casos de uso

- Atencion al cliente automatizada: la ventana declarada de 1.048.576 tokens permite mantener historial extenso y documentos adjuntos en memoria sin truncar; el ajuste de chino tradicional evita respuestas con caracteres mezclados.
- Agentes de programacion en linea de comandos: la LoRA Pi-Agent prepara el modelo para invocar herramientas y seguir procesos de varios pasos, mientras el descriptor `terminal-bench` indica orientacion a entornos de terminal; su despliegue en llama.cpp simplifica la integracion local.
- Revision de documentos escaneados o capturas: cargando `mmproj-F16.gguf` se pueden alimentar imagenes y texto a la vez y extraer datos en un modelo de un solo archivo.
- Despliegue local en estacion de trabajo de desarrollador: con 35 GB de pesos en Q4_K cabe en Mac de 48 GB (el autor reporta 43-51 t/s en M4 Pro 48 GB) o en GPUs de 48 GB, sin depender de la nube.
- Tareas de traduccion chino-ingles y normalizacion de chino simplificado a tradicional: las LoRA de idioma fueron creadas explicitamente para reducir mezcla y fugas, lo que lo hace apto para contenido editorial sin revision humana intensiva.
- Analisis de codigo y asistencia en repositorios: el contexto millon puede sostener varios ficheros completos en una sola peticion, util para explicar arquitecturas o generar parches.
- Servidor tras API compatible con OpenAI: las etiquetas `endpoints_compatible` y el formato GGUF permiten exponer el modelo en llama-server o vLLM y conectarlo a clientes existentes.
- Experimentacion y evaluacion de tecnicas de razonamiento eficiente: util como base local para comparar configuraciones de muestreo y decodificacion especulativa con la cabeza MTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta una cifra de rendimiento de inferencia: 43-51 t/s en un Apple M4 Pro de 48 GB con la variante de dos LoRA y un contexto de servidor de 8192 tokens. No hay datos de MMLU, HumanEval, GSM8K, Terminal-Bench ni de evaluaciones multimodales.

## Requisitos de hardware

- VRAM/RAM para inferencia: aproximadamente 33 GiB para `DenSpark.gguf` en Q4_K, mas 858 MiB para `mmproj-F16.gguf` si se usa vision.
- GPU recomendadas: A100 80 GB o H100 para servicio con contexto largo; RTX 6000 Ada/RTX A6000 o similares de 48 GB para carga completa en Q4; en conumo, el autor confirma funcionamiento en Mac M4 Pro con 48 GB de RAM unificada.
- Cabe en GPU de consumo: si el modelo completo no entra en tarjetas de 24 GB (4090/3090); requeriria offloading parcial a RAM o cuantizaciones menores no publicadas en este repositorio. Es necesario tener en cuenta que el repositorio solo ofrece Q4_K.
- Opciones de despliegue: llama.cpp/llama-server con `--jinja` (soporte explicito), vLLM y Ollama con deteccion automatica del archivo `mmproj` en el mismo directorio; se menciona oMLX/Splash para el caso de Apple, con un limite de memoria documentado de 507 en macOS.
- Latencia y throughput: 43-51 t/s en M4 Pro 48 GB con contexto de 8192; no disponible para GPU dedicada.
- Cadena de almacenamiento: el repo ocupa 36,1 GB, de modo que conviene prever espacio libre y tiempo de carga del orden de decenas de segundos en SSD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenSpark (wclin) | 56.376.690.560 totales declarados; base 35B-A3B | 1.048.576 | No disponible; 43-51 t/s en M4 Pro 48 GB | Apache-2.0 | GGUF Q4_K + mmproj F16 en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | No disponible en la informacion | No disponible | Apache-2.0 | Pesos originales y cuantizaciones de terceros |
| unsloth/Qwen4-35B-A3B-GGUF (UD-Q4_K_M) | 35B-A3B | No disponible en la informacion | No disponible | Apache-2.0 | GGUF cuantizado, sin los ajustes de idioma ni de agentes |
| wclin/DenSpark2 | No disponible en la informacion | No disponible en la informacion | No disponible | Apache-2.0 | Publicado el 23/12/2026, corrige el pensamiento desactivado |

La diferencia frente al base y a la cuantizacion de Unsloth son los tres LoRA incorporados (idioma y tool calling); frente a DenSpark2 la diferencia declarada es la correccion del modo de pensamiento.

## Limitaciones y advertencias

- El autor avisa de que en esta version el bloque de pensamiento puede estar desactivado, de modo que el razonamiento estructurado puede ser incompleto; recomienda evitar tareas de diseno de largo alcance y espera a DenSpark2.
- La licencia de todo componente es Apache-2.0, pero el modelo aparece marcado como `gated: true`, lo que puede requerir aceptar condiciones en el Hub para descargar ciertos archivos; conviene verificar antes de integrarlo en produccion.
- Las evaluaciones sistematicas de mezcla de chino tradicional, tool calling y revision conjunta de las tres LoRA por terceros no estan completadas segun el propio autor.
- El archivo solicita al menos 33 GiB de memoria durante la carga; en equipos con 32 GB o en sistemas que aplican limites de memoria mapeada (el autor cita un limite de 507 en oMLX/Splash) la carga puede fallar.
- La vision tiene un archivo separado obligatorio: sin `mmproj-F16.gguf` no existe capacidad multimodal.
- El modelo esta calibrado solo en Q4_K en este repo; usar cuantizaciones más bajas o más altas no esta soportado ni probado.
- El muestreo recomendado es temp=1.0, top_k=20, top_p=0.95; desviarse puede degradar la coherencia del razonamiento.
- No hay documentacion de idiomas soportados oficialmente ni de sesgos conocidos; los ajustes se centran en chino tradicional e ingles, de modo que otros idiomas pueden acusar fugas o degradacion.
- Riesgo de alucinacion no medido con benchmarks; en tareas factuales conviene validacion adicional.
- El autor no indica resultados en `terminal-bench` pese a incluirlo como etiqueta; la etiqueta describe el dominio previsto, no una puntuacion verificada.

## Enlaces

- Repositorio del modelo: https://huggingface.co/wclin/DenSpark
- Version corregida DenSpark2: https://huggingface.co/wclin/DenSpark2
- Base GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- LoRA de idioma (LPFchan): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- LoRA de agentes (Pi-Agent): https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- LoRA de correccion de fugas (Baguvics): https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
