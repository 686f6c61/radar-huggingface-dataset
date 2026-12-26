# Xylolabs/Qwen3-8B-GGUF

## Resumen

Xylolabs/Qwen3-8B-GGUF es un repositorio de cuantizaciones GGUF del modelo Qwen/Qwen3-8B, preparadas para su ejecución con llama.cpp en CUDA, Metal o CPU. El modelo base, Qwen3-8B, es un transformer denso de 8,19 mil millones de parámetros desarrollado por el equipo Qwen (Alibaba) y publicado con licencia Apache 2.0. Esta versión GGUF lo empaqueta en 19 variantes de cuantización, desde IQ1_S (2,116 GB) hasta Q8_0 (8,710 GB), cubriendo desde equipos de escritorio modestos hasta GPU de 12 GB o más con contexto de hasta 32K.

El valor diferencial de este repositorio es la documentación exhaustiva de la degradación de precisión: el autor publica matrices de divergencia KL (Wiki KL, Held KL y Chat KL) y porcentaje de acuerdo Top-1 frente a los pesos BF16 de referencia para cada variante. Esto permite elegir la cuantización óptima según el presupuesto de memoria y el margen de pérdida de calidad aceptable, algo poco frecuente en repositorios GGUF comunitarios.

Con 24.444 descargas y actualización en diciembre de 2026, el repositorio está orientado a desarrolladores que necesitan desplegar un modelo conversacional de 8B en local, con soporte de tool calling y un formato directamente consumible por llama.cpp, Ollama y servidores compatibles con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-8B), empaquetado GGUF para llama.cpp |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 32K segun la model card (ejemplo de comandos con `-c 8192`; el repo indica hasta 32K en GPU de 12 GB+) |
| Tipos de cuantizacion | 19 variantes: Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, IQ4_XS-imat, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S; sidecars `Qwen3-8B-2m.imatrix` y `Qwen3-8B-imat.imatrix` (10,70 MB cada uno) |
| Idiomas soportados | en, ko (segun metadatos del Hub y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama-cpp) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-8B, un transformer denso de 8,19B parametros. La model card del repositorio GGUF no detalla la arquitectura interna del base (numero de capas, dimensiones, mecanismos de atencion) ni los datos de entrenamiento, numero de tokens, composicion del dataset o si hubo RLHF/DPO. Esta informacion corresponde a la model card original de Qwen/Qwen3-8B, no incluida en la informacion proporcionada.

La contribucion tecnica de este repositorio es la cadena de cuantizacion: se usan imatrix (matrices de importancia) para generar las variantes I-quant, y se documenta numericamente el impacto de cada nivel de compresion frente a los pesos BF16 de referencia, evaluado sobre WikiText-2 (80 chunks), split held-out (40 chunks) y split de chat (40 chunks) con `-ngl 99 -c 512`. Se publican tanto la divergencia KL media como el acuerdo Top-1.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Cuantizacion optimizada para inferencia local con llama.cpp en CUDA, Metal y CPU.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de plantilla Jinja (`--jinja` en el quickstart), lo que habilita el formato de chat del modelo.
- Idiomas: ingles y coreano segun metadatos (el modelo base Qwen3 soporta mas idiomas, pero el repo declara en y ko).
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling explicito ni modo thinking; estas dependen del modelo base Qwen3-8B y no se detallan en esta model card.

## Casos de uso

- Despliegue local de un asistente conversacional en portatil o equipo de escritorio: con Q4_K_M (5,028 GB) o Q5_K_M (5,851 GB) se ejecuta en GPU consumer de 8-12 GB con llama.cpp, manteniendo un 93,35% - 96,03% de acuerdo Top-1 con BF16.
- Generacion de texto en produccion con presupuesto de VRAM ajustado: IQ4_XS (4,581 GB) ofrece 93,07% de Top-1 con menor huella que Q4_K_M, util en servidores compartidos o contenedores con limites estrictos de memoria.
- Contexto largo en GPU de 12 GB+: el repo indica que Q8_0 (8,710 GB) permite hasta 32K de contexto en GPU de 12 GB+ y Apple Silicon, adecuado para resumen de documentos extensos y conversaciones con historial largo.
- Evaluacion comparativa de cuantizaciones: las tablas KL y Top-1 publicadas permiten a investigadores seleccionar el punto de la curva tamano-calidad que mejor se ajusta a su tolerancia de degradacion.
- Integracion en pipelines de agentes de codigo: el quickstart esta disenado para que un agente de programacion ejecute el modelo con llama.cpp siguiendo las instrucciones de la model card.
- Prototipado con Ollama o llama-cli: el formato GGUF y el ejemplo `llama-cli -hf Xylolabs/Qwen3-8B-GGUF:Q5_K_M --jinja -c 8192 -ngl 99` facilitan pruebas rapidas sin infraestructura GPU dedicada.
- Inferencia en CPU para entornos sin GPU: las variantes Q3_K_M (4,124 GB) e inferiores permiten ejecucion en CPU con perdida controlada (88,17% Top-1 en Q3_K_M), util para entornos de desarrollo o edge.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El repositorio publica unicamente metricas de fidelidad de cuantizacion frente a BF16:

| Quant | Tamano | Wiki KL | Held KL | Chat KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 8,710 GB | 0,0015 | 0,0013 | 0,0014 | 98,29% |
| Q6_K | 6,726 GB | 0,0046 | 0,0042 | 0,0045 | 96,75% |
| Q5_K_M | 5,851 GB | 0,0078 | 0,0059 | 0,0066 | 96,03% |
| Q4_K_M | 5,028 GB | 0,0254 | 0,0231 | 0,0233 | 93,35% |
| Q4_K_S | 4,801 GB | 0,0289 | 0,0261 | 0,0264 | 93,12% |
| IQ4_NL | 4,793 GB | 0,0333 | 0,0310 | 0,0312 | 92,54% |
| IQ4_XS | 4,581 GB | 0,0277 | 0,0241 | 0,0284 | 93,07% |
| IQ4_XS-imat | 4,562 GB | 0,0350 | 0,0321 | 0,0347 | 92,35% |
| Q3_K_M | 4,124 GB | 0,0882 | 0,0980 | 0,0721 | 88,17% |
| IQ3_M | 3,896 GB | 0,1066 | 0,1060 | 0,1027 | 87,06% |
| IQ3_S | 3,790 GB | 0,1068 | 0,1062 | 0,1103 | 86,86% |
| IQ3_XXS | 3,370 GB | 0,1684 | 0,1676 | 0,1471 | 83,23% |
| Q2_K | 3,282 GB | 0,1941 | 0,1845 | 0,2879 | 82,55% |
| IQ2_M | 3,052 GB | 0,2832 | 0,3063 | 0,2589 | 78,64% |
| IQ2_S | 2,865 GB | 0,3992 | 0,4228 | 0,3809 | 74,83% |
| IQ2_XS | 2,696 GB | 0,4652 | 0,5661 | 0,4389 | 72,95% |
| IQ2_XXS | 2,490 GB | 0,6952 | 0,7837 | 0,6300 | 67,39% |
| IQ1_M | 2,256 GB | 1,1772 | 1,2976 | 1,1383 | 57,23% |
| IQ1_S | 2,116 GB | 1,9046 | 2,0081 | 1,6795 | 47,27% |

## Requisitos de hardware

- VRAM estimada: desde aproximadamente 2,5-3 GB con IQ2_XXS/IQ2_M hasta 8,7 GB con Q8_0; el repo indica que Q8_0 (8,710 GB) cabe en GPU de 12 GB+ con hasta 32K de contexto.
- GPU recomendadas: cualquier GPU consumer de 12 GB o mas (RTX 3060 12GB, RTX 4070, RTX 4090) para Q5_K_M/Q6_K/Q8_0; GPU de 8 GB para Q4_K_M/IQ4_XS; no se listan A100/H100 en la informacion disponible, aunque el formato GGUF permite ejecucion en ellas via llama.cpp.
- Apple Silicon: soportado via Metal, con Q8_0 y hasta 32K de contexto segun la model card.
- CPU: soportado por llama.cpp; las variantes Q3_K_M e inferiores estan orientadas a entornos con poca memoria.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), cualquier runtime compatible con GGUF como Ollama o LM Studio; el repo esta marcado como `endpoints_compatible`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion GGUF | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-GGUF | 8,19B | Hasta 32K | 19 variantes GGUF con metricas KL/Top-1 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (base) | 8,19B | No disponible en esta informacion | Peso BF16 original | Apache 2.0 | Hugging Face |
| Otras cuantizaciones GGUF de Qwen3-8B | 8,19B | Depende del runtime | GGUF sin metricas KL publicadas en esta informacion | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Las variantes de baja precision (IQ2_*, IQ1_*) muestran degradacion severa: IQ1_S cae al 47,27% de acuerdo Top-1 y IQ2_XXS al 67,39%; no son recomendables para tareas sensibles a calidad.
- Los datos de KL y Top-1 se midieron con `-ngl 99 -c 512` sobre un numero limitado de chunks (80/40/40); pueden no reflejar el comportamiento en contexto largo o dominios fuera de WikiText-2 y chat.
- La model card declara solo en y ko; el modelo base Qwen3-8B soporta mas idiomas, pero no se garantiza su calidad en esta ficha.
- No se documentan mitigaciones de sesgo ni tasas de alucinacion; al ser un modelo cuantizado, la cuantizacion puede amplificar errores puntuales.
- No se incluye informacion sobre tool calling, modo thinking ni agentes en esta model card; su disponibilidad depende del modelo base.
- El tamano del repo (79,0 GB) alberga las 19 variantes; descargar el repo completo requiere espacio considerable y conviene seleccionar solo el archivo de cuantizacion necesario.
- Licencia Apache 2.0 permite uso comercial con atribucion y distribucion de la licencia; verificar el cumplimiento con los terminos del modelo base Qwen/Qwen3-8B.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Guia del modelo en el Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-8b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Registro de benchmarks: https://huggingface.co/Xylolabs/Qwen3-8B-GGUF/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Qwen3-8B-GGUF/blob/main/accuracy-by-size.csv
