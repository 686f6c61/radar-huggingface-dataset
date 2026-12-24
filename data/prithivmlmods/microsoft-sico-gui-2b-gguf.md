# prithivMLmods/microsoft-Sico-GUI-2B-GGUF

## Resumen

Sico-GUI-2B es un agente GUI multimodal para Android de 2.000 millones de parametros publicado por Microsoft el 4 de diciembre de 2026 y afinado a partir de Qwen/Qwen3.5-2B. Observa la captura de pantalla del telefono, la tarea en lenguaje natural y los resumenes de pasos previos, y emite un bloque de razonamiento, un resumen de paso y una accion estructurada en XML (`click`, `type`, `scroll`, `navigate`, `answer`) normalizada a una rejilla de coordenadas `[0, 1000]`.

La version distribuida en este repositorio es la cuantizacion GGUF realizada por prithivMLmods, con variantes desde BF16 (3,9 GB) hasta IQ2_XXS (848 MB), calibradas con importance matrix (imatrix). Incluye soporte de Multi-Token Prediction (MTP) empaquetado en los pesos para decodificacion especulativa local sin modelo borrador separado.

Su relevancia inmediata es doble: por un lado, eleva la tasa de exito en AndroidWorld del 12,1 % (Qwen3.5-2B base) al 41,1 %; por otro, su ventana de 262.144 tokens y su licencia MIT lo hacen viable para automatizacion de dispositivos moviles en entornos de produccion y para investigacion reproducible en agentes de computer-use.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language) basado en Qwen/Qwen3.5-2B, con encoder de vision y proyector congelados durante el ajuste; cabezas MTP para decodificacion especulativa |
| Parametros totales | 1.942.653.248 (2B) |
| Parametros activos | no disponible (arquitectura densa, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L (entre otros listados en la model card) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizado con imatrix); pesos originales en safetensors en `microsoft/Sico-GUI-2B` |

## Arquitectura y entrenamiento

Sico-GUI-2B es un modelo denso multimodal (image-text-to-text) derivado de Qwen/Qwen3.5-2B al que se ha incorporado un encoder de vision y un proyector, ambos congelados durante el ajuste. El ajuste se realizo con LoRA de rango 16 (`alpha=32`) sobre todas las capas lineales del modelo de lenguaje, en siete rondas de un proceso de Data-Model Co-Evolution. La ronda final uso 153.048 ejemplos: 140.413 trayectorias de emulador y 12.635 ejemplos de capacidad de UI generados a partir de un State Machine Graph (SMG), acumulados en aproximadamente 3,2 dias de entrenamiento sobre 8 GPU NVIDIA H20.

La salida del modelo sigue un protocolo de tres partes: bloque de razonamiento, resumen de paso y llamada a herramienta XML con acciones GUI normalizadas a `[0, 1000]`. La variante GGUF publicada aqui anade Multi-Token Prediction (MTP): cabezas adicionales en la arquitectura principal que predicen varios tokens futuros en un unico forward pass, integrando decodificacion especulativa directamente en los pesos y evitando la necesidad de un modelo borrador externo. La cuantizacion usa calibracion por importance matrix (imatrix) para preservar las capas mas sensibles.

## Capacidades

- Razonamiento multimodal sobre capturas de pantalla: interpreta la pantalla actual del dispositivo y el estado de la interfaz.
- Generacion de acciones GUI estructuradas en XML: `click`, `type`, `scroll`, `navigate` y `answer`, con coordenadas en rejilla `[0, 1000]`.
- Planificacion multi-paso con resumen del paso anterior y ventana de 262.144 tokens para trazas largas.
- Soporte de tool calling mediante las etiquetas `<tool_call>` definidas en el protocolo de entrenamiento.
- Comportamiento de agente de computer-use en Android: navegacion por menus, introduccion de texto y ejecucion de tareas declaradas en lenguaje natural.
- Decodificacion especulativa integrada vía cabezas MTP en los GGUF publicados.
- Modalidad image-text-to-text: texto + imagen como entrada, texto como salida.
- Idioma: solo ingles.

## Casos de uso

- Automatizacion de QA de aplicaciones Android: el agente puede recorrer flujos de usuario sobre el emulador, emitir acciones y registrar fallos; la ventana de 262.144 tokens permite mantener memoria de sesiones largas de prueba sin reiniciar el contexto.
- Asistentes de accesibilidad movil: convierte ordenes en lenguaje natural en secuencias de acciones sobre la UI, con coordenadas normalizadas que funcionan en distintas resoluciones.
- Ejecucion de tareas repetitivas en dispositivos gestionados: aprovisionamiento de aplicaciones, cambios de ajustes o rellenado de formularios sobre el emulador.
- Investigacion en computer-use agents: modelo base de 2B bajo licencia MIT para experimentos reproducibles con el harness Sico-GUI y su plantilla de prompt de sistema.
- Rastreo y monitorizacion de regresiones de UI: el modelo puede revisar pantallas y verificar que el estado visible coincide con el esperado.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ3 e IQ4 permiten ejecutar el agente en GPU consumer o incluso en dispositivos con poca memoria.
- Generacion de trayectorias sinteticas: uso del agente como generador de datos de interaccion para entrenar otros modelos de UI.

## Benchmarks y rendimiento

| Benchmark | Modelo | Resultado |
|---|---|---|
| AndroidWorld (116 tareas, media de 3 ejecuciones) | Qwen3.5-2B base | 12,1 % |
| AndroidWorld | Sico-GUI-0.8B | 29,0 % |
| AndroidWorld | Sico-GUI-2B | 41,1 % |
| AndroidWorld | Sico-GUI-4B | 54,3 % |
| AndroidWorld | Sico-GUI-9B | 61,5 % |

Sico-GUI-2B representa una mejora de +29,0 puntos sobre el modelo base, la mayor ganancia de la familia segun la model card. No se publican resultados de MMLU, HumanEval, GSM8K ni de benchmarks de codigo o matematicas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar overhead de contexto): BF16 ~3,9 GB; IQ4_NL/IQ4_XS ~1,2-1,3 GB; IQ3_M ~1,1 GB; IQ2_M ~918 MB; IQ2_XXS ~848 MB. El contexto de 262.144 tokens anade una huella KV significativa, por lo que en contextos largos conviene reservar VRAM adicional.
- GPU recomendadas: NVIDIA H20 (entrenamiento del modelo base), A100/H100 para el BF16 con contexto largo, RTX 4090 para cuantizaciones IQ4/IQ3 con contexto moderado.
- Compatibilidad con GPU consumer: si, con cuantizaciones de 4 bits o inferiores cabe en GPUs de 8 GB o menos; la variante BF16 cabe en tarjetas de 8-12 GB.
- Opciones de despliegue: llama.cpp (llama-cli), llama-cpp-python, `transformers` (para los pesos originales), vLLM (==0.24.0 segun la model card) y backends compatibles con GGUF.
- Latencia y throughput: no se han publicado mediciones concretas. Las cabezas MTP estan pensadas para acelerar la generacion en local, pero faltan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-2B (este) | 2B | 262.144 | 41,1 % | MIT | GGUF en prithivMLmods; base en microsoft/Sico-GUI-2B |
| Sico-GUI-0.8B | 0,8B | no disponible | 29,0 % | MIT | misma familia Sico |
| Sico-GUI-4B | 4B | no disponible | 54,3 % | MIT | misma familia Sico |
| Sico-GUI-9B | 9B | no disponible | 61,5 % | MIT | misma familia Sico |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | 12,1 % | no disponible | Hugging Face |

La familia Sico-GUI cubre el rango 0,8B-9B con la misma licencia MIT y el mismo harness, por lo que la eleccion entre variantes depende del presupuesto de VRAM y de la tasa de exito tolerable.

## Limitaciones y advertencias

- Solo soporta ingles; las tareas en otros idiomas no estan cubiertas explicitamente.
- El dominio es Android GUI; no hay evidencia de generalizacion a escritorio, iOS ni a interfaces fuera de pantalla movil.
- Riesgo de alucinacion de acciones y de interpretacion erronea de la captura: el agente puede emitir clics sobre elementos que no existen o con coordenadas desviadas.
- Las cuantizaciones de 2 y 3 bits (IQ2_*, Q3_K_S) conllevan perdida de calidad perceptible; para produccion se recomienda IQ4_XS o IQ4_NL.
- El contexto maximo de 262.144 tokens incrementa de forma notable la memoria KV y el coste por paso en sesiones largas.
- Los resultados de AndroidWorld (41,1 %) implican que ~59 % de tareas fallan: no es adecuado para automatizacion sin supervision ni para acciones irreversibles.
- La licencia MIT de este repositorio cubre los pesos GGUF derivados; conviene verificar las condiciones del modelo base `microsoft/Sico-GUI-2B` antes de uso comercial.
- No hay datos de sesgos publicados en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/microsoft-Sico-GUI-2B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Modelo Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Archivo BF16: https://huggingface.co/prithivMLmods/microsoft-Sico-GUI-2B-GGUF/blob/main/microsoft-Sico-GUI-2B.BF16.gguf
- Variante recomendada IQ4_XS: https://huggingface.co/prithivMLmods/microsoft-Sico-GUI-2B-GGUF/blob/main/microsoft-Sico-GUI-2B.IQ4_XS.gguf
- Variante recomendada IQ4_NL: https://huggingface.co/prithivMLmods/microsoft-Sico-GUI-2B-GGUF/blob/main/microsoft-Sico-GUI-2B.IQ4_NL.gguf
