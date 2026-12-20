# oaica/oaica-35b-a3b-malay-general-oqm

## Resumen

OAICA 35B-A3B Malay es un modelo de lenguaje de tipo Mixture of Experts (MoE) derivado de la base Qwen3.5-35B-A3B, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Lo desarrolla OAICA (licencia de BizTransit Sdn Bhd) y esta especializado en malayo mediante continuacion de preentrenamiento y ajuste supervisado (CPT+SFT). Incluye ademas una torre de vision Qwen3.5 embebida, lo que le habilita para tareas multimodales de imagen a texto.

Su rasgo diferencial no es solo el idioma, sino el formato de distribucion: se publica como un unico contenedor `.oqm` cifrado de 23.955.192.768 bytes (k4h), con pesos no legibles en claro y arranque condicionado a una clave de licencia (key id 9, lease-gated). Requiere un tokenizer sidecar (`TD2s.tok`) porque el contenedor es anterior al formato TOK1 embebido.

Es relevante porque combina una ventana nativa de 262.144 tokens ampliable a 1.048.576 mediante YaRN x4, vision integrada y un perfil MoE de bajo coste de activacion (3B activos), todo dentro de un esquema de licencia restrictivo y cifrado que condiciona por completo su despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen3.5-35B-A3B) con torre de vision Qwen3.5 embebida |
| Parametros totales | 35B |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 262.144 nativa; 1.048.576 con YaRN x4 (mismos bytes, flags en runtime) |
| Tipos de cuantizacion | Contenedor k4h (formato propietario cifrado); KV cache configurable en FP4, F16 e I8 |
| Idiomas soportados | Malayo (especializacion via CPT+SFT); resto no disponible |
| Licencia | other (BizTransit Sdn Bhd, 891234-X); requiere clave de licencia para arrancar |
| Formato de pesos | `.oqm` cifrado (contenedor unico, k4h) + tokenizer sidecar `TD2s.tok` |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3.5-35B-A3B, un transformer de tipo Mixture of Experts con 35B parametros totales y 3B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso equivalente. Sobre esa base se aplico CPT (continuacion de preentrenamiento) y SFT (ajuste supervisado) orientados al idioma malayo, segun indica la model card. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO: esos datos no estan disponibles.

La innovacion tecnica destacable es el empaquetado: los pesos se distribuyen en un contenedor `.oqm` cifrado (k4h) de 23.955.192.768 bytes, con integridad verificable por sha256, y el arranque exige una clave de licencia (`OAICA_LICENSE_KEY`). El contexto extendido a 1M se obtiene en runtime con flags de YaRN (`OAICA_ROPE_YARN=1`, factor 4, contexto original 262.144) sin cambiar los bytes del artefacto. La model card cita como referencia un artefacto hermano (kat-coder) verificado a 1M con recuperacion de una aguja de 948.915 tokens.

## Capacidades

- Generacion de texto y razonamiento en malayo, con especializacion via CPT+SFT.
- Procesamiento de codigo y matematicas: heredado de la base Qwen3.5, aunque no se documentan resultados especificos.
- Vision: torre Qwen3.5 embebida; la model card reporta transcripcion literal de una imagen PNG con el texto "OAICA VISION 42".
- Contexto largo: ventana nativa de 262.144 tokens y extension a 1.048.576 con YaRN x4.
- Eficiencia MoE: 3B parametros activos por token sobre 35B totales.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se documenta malayo; el resto no disponible.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en malayo: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a sus 262.144 tokens nativos, utiles para hilos de soporte extensos o historiales de cliente.
- Analisis de documentos legales o administrativos en malayo: la ventana de 1M con YaRN permite procesar contratos o expedientes completos en una sola pasada, con la advertencia de que requiere al menos 80 GB de memoria.
- Procesamiento de imagenes con salida textual en malayo: la torre de vision embebida permite transcribir o describir imagenes (formularios, documentos escaneados) dentro del mismo modelo, sin pipeline multimodal separado.
- Resumen y extraccion de informacion de corpus largos: con 1M de contexto se pueden resumir libros, actas o normativas completas, aprovechando el bajo coste de activacion del MoE (3B activos).
- Asistente de codigo para equipos en Malasia: la base Qwen3.5 aporta capacidades de codigo, y el ajuste en malayo facilita interacciones bilingues en entornos de desarrollo locales.
- Despliegue on-premise con control de licencia: el cifrado `.oqm` y el arranque con clave encajan en escenarios corporativos que exigen distribucion controlada de pesos y trazabilidad (sha256 verificable).
- Investigacion sobre modelos MoE especializados en lenguas de bajos recursos: el artefacto sirve como caso de estudio de CPT+SFT sobre una base MoE con empaquetado cifrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo aporta dos verificaciones cualitativas: la transcripcion literal de un PNG con el texto "OAICA VISION 42" y la referencia a un artefacto hermano (kat-coder) con recuperacion de una aguja de 948.915 tokens en contexto de 1M. No hay cifras de MMLU, HumanEval, GSM8K ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: el contenedor ocupa 23.955.192.768 bytes (aproximadamente 22,3 GiB) en disco; la memoria de inferencia depende de la cuantizacion k4h y de la KV cache.
- Contexto de 1M: la model card indica que necesita al menos 80 GB, con KV en I8+FP4 de aproximadamente 5.888 MiB por slot a 1M.
- GPU recomendadas: no se especifican modelos concretos; por el requisito de 80 GB para 1M, encajan A100 80GB, H100 80GB o configuraciones multi-GPU.
- Cabe en GPU consumer: no disponible; el requisito de 80 GB para 1M descarta GPU consumer para ese modo, y no se documenta el consumo a 262k.
- Opciones de despliegue: servidor propietario `oaica_server` con flags de entorno (`OAICA_OQM`, `OAICA_TOKENIZER`, `OAICA_OQM_STANDALONE`, `OAICA_KV_FP4`, `OAICA_KV_F16`, `OAICA_KV_I8`, `OAICA_LICENSE_KEY`, `OAICA_ROPE_YARN*`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato cifrado `.oqm` probablemente impide su uso directo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OAICA 35B-A3B Malay | 35B totales / 3B activos (MoE) | 262.144 nativa; 1.048.576 con YaRN | other (BizTransit Sdn Bhd), cifrado con clave | Contenedor `.oqm` cifrado + tokenizer sidecar |
| Qwen3.5-35B-A3B (base) | 35B totales / 3B activos (MoE) | no disponible en esta ficha | no disponible en esta ficha | Pesos abiertos en Hugging Face |
| Modelos malayos densos de ~7-9B | ~7-9B | no disponible | variable | Pesos abiertos |

La comparativa numerica de rendimiento no esta disponible. La diferencia principal frente a la base Qwen3.5-35B-A3B es la especializacion en malayo via CPT+SFT, la torre de vision embebida y el empaquetado cifrado con licencia; frente a modelos malayos densos de menor tamano, la ventaja estructural es el perfil MoE (3B activos) y la ventana de 262k-1M.

## Limitaciones y advertencias

- Licencia restrictiva: `other` de BizTransit Sdn Bhd (891234-X); el uso comercial exige clave de licencia y el contenedor no contiene pesos en claro, lo que impide auditoria directa del modelo.
- Cifrado y dependencia de proveedor: el formato `.oqm` y el servidor `oaica_server` son propietarios; no hay constancia de soporte en vLLM, llama.cpp, Ollama o TGI.
- Tokenizer sidecar obligatorio: `TD2s.tok` debe acompanar al contenedor porque este predata del formato TOK1 embebido; omitirlo impide la carga.
- Contexto extendido costoso: 1M con YaRN x4 requiere al menos 80 GB y KV de aproximadamente 5.888 MiB por slot, lo que limita el despliegue a hardware de datacenter.
- Idiomas: solo se documenta malayo; el comportamiento en castellano u otros idiomas no esta verificado.
- Sesgos y alucinacion: no hay informacion publicada sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- Sin benchmarks: no existen cifras publicadas de MMLU, HumanEval, GSM8K ni similares, por lo que la evaluacion comparativa es imposible con los datos disponibles.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia comunitaria sobre su comportamiento real.
- Tool calling y agentes: no documentados; no deben asumirse en produccion sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/oaica/oaica-35b-a3b-malay-general-oqm
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
