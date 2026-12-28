# V3sr/NemoChonk-Flash-422B-A24B-chonk-GGUF

## Resumen
NemoChonk-Flash-422B-A24B-chonk-GGUF es una cuantizacion en formato GGUF del modelo multimodal mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por el usuario V3sr. El modelo base es un transformer MoE de gran escala con 433.775.134.547 parametros totales y aproximadamente 24.000 millones de parametros activos por token, disenado para tareas de imagen-texto-a-texto y conversacion.

La relevancia de esta ficha radica en que V3sr ofrece packs cuantizados en splits de 6 archivos que permiten ejecutar el modelo en una sola GPU mediante llama.cpp y chonk.cpp, manteniendo el tronco en BF16 y cuantizando solo los expertos enrutados. Incluye variantes IQ2_XS, IQ2_M, IQ3_XS, MXFP4 y Q4_K_M, ademas de una cabeza MTP standalone y proyectores de vision opcionales.

Al tratarse de una cuantizacion comunitaria, no hay datos de entrenamiento, idiomas ni benchmarks publicados en la informacion disponible; la licencia heredada es la mistral-5-ecosystem-open-weight-license.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con componentes SSM/Mamba, atencion, k-pool indexer, expertos compartidos y rutados |
| Parametros totales | 433.775.134.547 |
| Parametros activos | ~24B (indicado por A24B) |
| Longitud de contexto | No disponible en la informacion; el ejemplo de ejecucion usa `-c 32768` |
| Tipos de cuantizacion | IQ2_XS, IQ2_M, IQ3_XS, MXFP4 (native), Q4_K_M; tronco en BF16, normas/iHC en F32 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF (splits de 6 archivos + MTP y mmproj opcionales) |

## Arquitectura y entrenamiento
La model card del cuantizador indica que se trata de un MoE nativo del modelo base, con tronco BF16, expertos rutados cuantizados y componentes especificos como atencion, SSM/Mamba, expertos compartidos, k-pool indexer, embeddings y LM head. Se menciona que las normas, routers e iHC (`hc_*`) permanecen en F32. El modelo base declara pipeline de image-text-to-text, y se suministran proyectores de vision (`mmproj`) en Q8_0 y BF16, asi como una cabeza NextN/MTP en MXFP4.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset, procesos de RLHF/DPO ni innovaciones tecnicas del modelo base en la informacion proporcionada. El cuantizador indica que uso un `imatrix.gguf` publico (credito a Xylolabs) para calibrar los expertos rutados desde MXFP4 nativo, y que la variante IQ3_XS incluye el fix upstream Wiener (#35058). No se han medido KLD frente a BF16.

## Capacidades
- Generacion de texto y conversacion multi-turno (pipeline image-text-to-text).
- Procesamiento de vision mediante proyectores `mmproj-*.gguf` (Q8_0 o BF16).
- Razonamiento y generacion de codigo presumibles en un modelo de esta familia, aunque no se detallan en la informacion disponible.
- Soporte de MTP (Multi-Token Prediction) con la cabeza `mtp-*.gguf`.
- Compatibilidad con llama.cpp y chonk.cpp, incluyendo `llama-server`.
- Soporte de tool calling y agentes: no disponible en la informacion.
- Idiomas: no disponible.

## Casos de uso
- Asistente multimodal en local: desplegando llama-server con el pack IQ2_M y el proyector `mmproj`, se puede procesar imagen y texto para consultas conversacionales en una GPU con cache MoE ajustado.
- Prototipado de agentes con ojos: el pipeline image-text-to-text permite incorporar vision a flujos de razonamiento multimodal en entornos de desarrollo.
- Investigacion en inferencia MoE de gran escala: los splits de 6 archivos permiten estudiar el comportamiento de distintos niveles de cuantizacion (de IQ2_XS a Q4_K_M) sobre un MoE de 422B en una sola GPU.
- Generacion asistida con MTP: la cabeza NextN/MTP acelera la decodificacion en escenarios de chat donde la latencia es critica.
- Evaluacion de calidad de cuantizacion: util para comparar IQ2_XS, IQ2_M, IQ3_XS, MXFP4 y Q4_K_M en tareas reales antes de fijar un pack en produccion.
- Despliegue conversacional autoalojado: al usar llama.cpp, se puede integrar en servidores internos sin dependencia de APIs externas, siempre que se respete la licencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no ha medido KLD frente a BF16.

## Requisitos de hardware
- VRAM estimada: el pack mas pequeno (IQ2_XS) ocupa 144,66 GiB en disco; IQ2_M 158,74 GiB; IQ3_XS 189,42 GiB; MXFP4 237,59 GiB; Q4_K_M 268,98 GiB. El autor sugiere `--moe-cache-mib 14336` para el ejemplo con IQ2_M, lo que indica que se requiere acelerador con VRAM amplia para cachear expertos.
- GPU recomendadas: no disponibles de forma explicita; por el tamano de los packs se orienta a GPUs de centro de datos (A100 80GB, H100 80GB) o sistemas con memoria unificada de gran capacidad.
- Cabida en GPU de consumo: no disponible; el ejemplo de la model card apunta a configuraciones fuera del rango de consumer GPU convencional.
- Opciones de despliegue: llama.cpp (`llama-server`) y chonk.cpp; el autor emplea la bandera `-cmoe`, `-lm none` y `-ngl 99`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye modelos comparables ni resultados de rendimiento del modelo base o de las cuantizaciones.

## Limitaciones y advertencias
- No hay datos de benchmarks ni de KLD frente a BF16; el impacto de la cuantizacion de expertos en la calidad final no esta medido.
- Los idiomas soportados no estan documentados en la ficha; podrian existir limitaciones en lenguas minoritarias.
- Riesgo de alucinacion inherente a modelos generativos de gran tamano; no cuantificado.
- La licencia `mistral-5-ecosystem-open-weight-license` impone condiciones de uso que deben revisarse antes de desplieguestes comerciales.
- El modelo base pertenece a una familia de 422B/24B activos; el consumo de memoria es elevado incluso en las variantes mas agresivas (144 GiB para IQ2_XS).
- Algunos packs requieren ajustes especificos de version de llama.cpp (por ejemplo, el fix Wiener #35058 en IQ3_XS); conviene verificar compatibilidad.
- La cuantizacion IQ2_XS puede degradar notablemente la calidad de los expertos rutados al ser un nivel de 2 bits; no hay evaluaciones publicadas que lo confirmen o desmientan.

## Enlaces
- Hugging Face: https://huggingface.co/V3sr/NemoChonk-Flash-422B-A24B-chonk-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Repositorio chonk.cpp: https://github.com/V3sr/chonk.cpp
- Coleccion de packs verificados: https://huggingface.co/collections/V3sr/chonkcpp-verified-single-gpu-moe-packs-6b2c3c4862fe30a887bae8be
- Licencia (LICENSE.md en el repo del modelo): https://huggingface.co/V3sr/NemoChonk-Flash-422B-A24B-chonk-GGUF/blob/main/LICENSE.md
