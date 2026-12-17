# UGREENDEV/LLM-MiniCPM5-15B-A2.5B-T20

## Resumen

LLM-MiniCPM5-15B-A2.5B-T20 es un paquete de despliegue en formato RKNN publicado por UGREENDEV a partir del modelo base OpenBMB/MiniCPM5-15B-A2.5B, un modelo de generacion de texto con arquitectura de mezcla dispersa de expertos (MoE) de aproximadamente 15.000 millones de parametros totales y unos 2.500 millones activos por token. No se trata de un modelo entrenado desde cero por UGREENDEV, sino de una conversion, segmentacion y cuantizacion en precision mixta de los pesos originales de OpenBMB para su ejecucion sobre aceleradores NPU Rockchip RK1828.

El repositorio ocupa 11,5 GB e incluye una unica configuracion operativa, `MiniCPM5-15B-A2.5B-w4a16-8-68608-normal-kv-int4-3cards`, pensada para repartirse en tres tarjetas o segmentos con 8 nucleos NPU cada uno, cuantizacion w4a16 en los tres segmentos y cache KV en int4. Cada segmento declara una ventana de contexto de 68.608 tokens (67k).

Su relevancia es practica: permite ejecutar un MoE de 15B en hardware de borde con NPU en lugar de GPU, con una huella de memoria muy reducida gracias a la combinacion de pesos de 4 bits con activaciones de 16 bits y KV cache de 4 bits. La licencia es Apache 2.0, heredada del modelo original de OpenBMB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla dispersa de expertos (MoE), transformer; conversion RKNN con segmentacion en 3 partes |
| Parametros totales | ~15.000 millones (segun model card del modelo base) |
| Parametros activos | ~2.500 millones por token |
| Longitud de contexto | 68.608 tokens (67k) por segmento |
| Tipos de cuantizacion | w4a16 en los tres segmentos (llm_seg0, llm_seg1, llm_seg2); KV cache int4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (configuracion de despliegue para NPU RK1828); el repo tambien aparece etiquetado como gguf |

## Arquitectura y entrenamiento

El modelo subyacente, OpenBMB/MiniCPM5-15B-A2.5B, emplea una arquitectura de mezcla dispersa de expertos con unos 15B de parametros totales y aproximadamente 2,5B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. El repositorio de UGREENDEV no documenta el proceso de entrenamiento original (numero de tokens, composicion del dataset, fases de RLHF o DPO); esa informacion corresponde a la model card de OpenBMB, que no se incluye en el material disponible.

La innovacion tecnica de esta publicacion es la ruta de despliegue: los pesos se convierten a RKNN, se dividen en tres segmentos (`llm_seg0`, `llm_seg1`, `llm_seg2`) y se cuantizan con precision mixta w4a16, con la cache KV tambien en int4. Cada segmento se configura con 8 nucleos NPU y una ventana de contexto de 68.608 tokens, distribuida en tres tarjetas. El runtime RKNN declarado es v1.2.0 y el chip soportado es RK1828.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del repositorio.
- Razonamiento y generacion de codigo: no documentado en la informacion disponible.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles (los idiomas no aparecen declarados).
- Capacidad especial: ejecucion en NPU Rockchip RK1828 con pesos w4a16 y KV cache int4, con contexto de 68.608 tokens por segmento.
- Endpoints compatibles (`endpoints_compatible`), lo que sugiere integracion mediante API compatible con endpoints estandar.

## Casos de uso

- Inferencia en dispositivos de borde con NPU Rockchip RK1828: el paquete esta disenado para ejecutarse en tres tarjetas con 8 nucleos NPU cada una, lo que permite desplegar un MoE de 15B en hardware embebido sin GPU dedicada.
- Asistentes conversacionales locales con contexto largo: la ventana de 68.608 tokens por segmento permite mantener conversaciones multi-turno extensas o procesar documentos largos en el propio dispositivo.
- Procesamiento de documentos en el borde: con 67k tokens de contexto y cuantizacion int4 en KV cache, es adecuado para resumen y extraccion de informacion sobre contratos, informes o expedientes sin enviar datos a la nube.
- Integracion mediante API compatible con endpoints: la etiqueta `endpoints_compatible` facilita conectar el modelo a backends existentes que esperan una interfaz tipo OpenAI, simplificando la sustitucion de modelos en pipelines ya desplegados.
- Prototipado de aplicaciones de IA en hardware UGREEN: al estar publicado por UGREENDEV con configuracion especifica para RK1828, sirve como referencia para validar despliegues en dispositivos de esa familia.
- Evaluacion de cuantizacion w4a16 en MoE: util para investigadores que quieran medir la degradacion de calidad al pasar un MoE de 15B a pesos de 4 bits con activaciones de 16 bits y KV cache int4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el repositorio completo ocupa 11,5 GB; la configuracion se reparte en tres segmentos con 8 nucleos NPU cada uno, con pesos w4a16 y KV cache int4.
- GPU recomendadas: no aplica; el paquete esta orientado a NPU Rockchip RK1828 (runtime RKNN v1.2.0).
- Compatibilidad con GPU de consumo: no disponible; el formato RKNN no es ejecutable directamente en GPU NVIDIA/AMD.
- Opciones de despliegue: runtime RKNN v1.2.0 sobre RK1828, con tres tarjetas y 8 nucleos NPU por segmento; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI para esta configuracion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| LLM-MiniCPM5-15B-A2.5B-T20 (UGREENDEV) | ~15B totales, ~2,5B activos (MoE) | 68.608 tokens | Apache 2.0 | RKNN para NPU RK1828, w4a16, KV int4 |
| OpenBMB/MiniCPM5-15B-A2.5B | ~15B totales, ~2,5B activos (MoE) | no disponible en esta ficha | Apache 2.0 | Pesos originales del modelo base |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva, ya que no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye la model card completa de OpenBMB; datos como idiomas, entrenamiento y benchmarks no estan disponibles aqui.
- La model card del autor prohibe explicitamente el jailbreaking deliberado, la inyeccion de prompts y la provocacion de salidas daninas; el uso debe ser licito y con las salvaguardas adecuadas.
- El modelo se distribuye "tal cual" (as is), sin garantias.
- La configuracion esta ligada a un chip concreto (RK1828) y a una version de runtime concreta (RKNN v1.2.0); usar ficheros de configuraciones distintas o versiones no coincidentes puede fallar.
- La cuantizacion w4a16 y la KV cache int4 pueden introducir degradacion de calidad frente a los pesos originales en precision completa; no se han publicado mediciones al respecto.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero aplicables a cualquier LLM generativo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validacion.
- Verificar la integridad con `sha256sum -c SHA256SUMS` antes del despliegue, segun indica la documentacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UGREENDEV/LLM-MiniCPM5-15B-A2.5B-T20
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Seccion de limitaciones del modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B#limitations-and-disclaimer
