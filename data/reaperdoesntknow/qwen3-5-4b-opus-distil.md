# reaperdoesntknow/Qwen3.5-4B-Opus-Distil

## Resumen

Qwen3.5-4B-Opus-Distil es un ajuste fino (finetune) del modelo Qwen3.5 de 4B de parametros, distribuido en formato GGUF por el usuario reaperdoesntknow. El nombre sugiere una destilacion de estilo de salida orientada a "Opus" (termino asociado a modelos Claude de Anthropic), aunque la model card no documenta el proceso de destilacion ni los datos empleados. El modelo es multimodal: incluye un proyector mmproj para vision, y esta pensado para ejecutarse con llama.cpp.

La relevancia practica de esta ficha es que se trata de un artefacto listo para inferencia local (LLM y VLM) mediante llama-cli y llama-mtmd-cli, con cuantizacion Q4_K_M y proyeccion multimodal en BF16. Cuenta con 6.233 descargas en el Hub, aunque solo 1 like, lo que indica un uso activo pero poca validacion comunitaria. La model card no aporta datos de entrenamiento, licencia, idiomas ni benchmarks, por lo que la mayoria de especificaciones figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5), multimodal con proyector visual (mmproj) |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M y BF16 (proyector mmproj) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B y ha sido ajustado y convertido a GGUF con Unsloth, segun la model card. Se distribuyen dos ficheros: el cuerpo del modelo en cuantizacion Q4_K_M (`unsloth_Qwen3.5-4B__project-opus-distil_1783098194.Q4_K_M.gguf`) y el proyector multimodal en BF16 (`unsloth_Qwen3.5-4B__project-opus-distil_1783098194.BF16-mmproj.gguf`). La presencia de mmproj y las etiquetas `vision-language-model` y `conversational` confirman que es un modelo de vision-lenguaje conversacional.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. El nombre "project-opus-distil" sugiere un entrenamiento orientado a imitar el estilo de respuestas de un modelo tipo Opus, pero es una inferencia no confirmada por el autor. Tampoco se documenta la longitud de contexto del Qwen3.5 base ni innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational`.
- Capacidades de vision-lenguaje: procesa imagenes mediante el proyector mmproj (`llama-mtmd-cli`).
- Soporte de tool calling / function calling: no disponible; no se documenta.
- Soporte de agentes y razonamiento multi-paso: no disponible; no se documenta.
- Capacidades multilingues: no disponibles; no se explicitan idiomas.
- Modo de razonamiento (thinking): no disponible; la model card no lo menciona.
- Compatible con endpoints (`endpoints_compatible`) y con llama.cpp (`--jinja` para plantillas de chat).

## Casos de uso

- Asistente conversacional local en escritorio: el modelo, en Q4_K_M, ocupa alrededor de 2,5-3 GB y puede ejecutarse en CPU o GPU consumer mediante `llama-cli`, sirviendo como chatbot privado sin conexion.
- Analisis de imagenes con descripcion o QA visual: con `llama-mtmd-cli` y el fichero mmproj BF16 se puede interrogar sobre imagenes (capturas, diagramas, fotos) en local.
- Prototipado rapido de aplicaciones RAG o agentes: al ser compatible con `--jinja` y endpoints, se puede integrar en servidores locales tipo llama-server para pruebas de pipelines.
- Documentacion tecnica y resumenes: un modelo 4B conversacional es util para resumir notas o correos en entornos con recursos limitados.
- Educacion y experimentacion con destilaciones: como artefacto ajustado tipo "distil", puede servir para investigar el efecto de destilaciones de estilo a bajo coste, dado su tamano reducido.
- Integracion en entornos sin GPU: la cuantizacion Q4_K_M permite ejecucion en portatiles con 8-16 GB de RAM, ideal para demos offline y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q4_K_M de 4,2B parametros ronda los 2,5-3 GB; el proyector mmproj BF16 anade varias decenas o cientos de MB adicionales.
- GPU recomendadas: cualquier GPU con >= 4 GB de VRAM para modo texto; para vision, >= 6 GB es mas comodo. Modelos como RTX 3060, RTX 4060, RTX 4090, A10, A100 o H100 son compatibles, aunque el modelo es pequeno para GPUs de datacenter.
- Cabe en GPU consumer: si, en GPUs de 6 GB o mas para modo texto; en vision probablemente en 8 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`, `llama-server`), y hogging via Ollama, LM Studio o similar por ser GGUF. No se reporta soporte directo de vLLM o TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Opus-Distil (este) | ~4,2 B | no disponible | no disponible | GGUF | Finetune multimodal destilado |
| Qwen3.5-4B (base) | ~4 B | no disponible | no disponible | safetensors/GGUF | Modelo original del que deriva |
| No disponible | - | - | - | - | No se dispone de datos fiables de alternativas comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Licencia no especificada: no se indica si permite uso comercial; usarlo en produccion exige consultar al autor y verificar la licencia del Qwen3.5 base.
- Sin datos de entrenamiento ni evaluacion: la model card no documenta datos, tokens, ni benchmarks, lo que impide saber la calidad real del finetune frente al base.
- Riesgo de alucinacion: inherente a modelos 4B; sin benchmarks no hay evidencia de robustez.
- Idiomas no declarados: no se confirma el soporte multilingue ni la calidad en castellano.
- Cabeza mmproj en BF16: el proyector multimodal consume memoria adicional y requiere usar `llama-mtmd-cli` o pipelines que lo integren.
- Popularidad baja: solo 1 like pese a 6.233 descargas, lo que sugiere escasa validacion de la comunidad.
- Nombre "Opus-Distil" sin documentar: puede implicar estilo de salida particular que no se haya evaluado formalmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-4B-Opus-Distil
- Repositorio Unsloth: https://github.com/unslothai/unsloth
