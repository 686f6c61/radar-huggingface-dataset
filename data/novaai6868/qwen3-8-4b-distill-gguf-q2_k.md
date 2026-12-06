# NovaAI6868/Qwen3.8-4B-Distill-GGUF-Q2_K

## Resumen

Qwen3.8-4B-Distill-GGUF-Q2_K es una cuantizacion agresiva en formato GGUF (Q2_K con matriz de importancia) del modelo empero-ai/Qwen3.8-4B, una destilacion de parametros completos del hipotetico Qwen3.8 2.4T A95B sobre la arquitectura Qwen3.5-4B de Alibaba. El repositorio lo publica el usuario NovaAI6868 y su unico proposito es ofrecer una variante de muy bajo consumo de memoria (2,044 GB) ejecutable en llama.cpp, Ollama, LM Studio, Jan o KoboldCpp con builds recientes que soporten la arquitectura Qwen3.5 y Gated DeltaNet.

El modelo resuelve el problema de desplegar un modelo de razonamiento de ~4.326 millones de parametros en entornos donde la VRAM o la RAM es el limite duro: con Q2_K cabe en unos 2,5 GB de VRAM con contexto modesto. La contrapartida es explicita en la model card: la cuantizacion a 2 bits degrada la calidad de forma notable frente a Q4_K_M y superiores, especialmente en cadenas de razonamiento largas.

La relevancia actual es doble: por un lado, demuestra el flujo de cuantizacion con imatrix sobre arquitecturas hibridas (tres capas Gated DeltaNet por cada capa de atencion completa); por otro, su licencia custom (gratuita solo para uso personal y no comercial) lo convierte en un caso de estudio sobre las restricciones de licencia en derivados de modelos Apache-2.0. El contexto declarado es de 262.144 tokens y el modelo solo declara soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen35` hibrida: Gated DeltaNet + atencion completa cada 4 capas |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q2_K con imatrix (unico fichero publicado); Q4_K_M y superiores en el repo base empero-ai |
| Idiomas soportados | en (solo ingles declarado) |
| Licencia | novaai6868-custom (uso personal/no comercial gratuito; comercial con licencia de pago) |
| Formato de pesos | GGUF (llama.cpp) |
| Capas | 33 |
| Dimension de embedding | 2560 |
| Cabezas de atencion (KV) | 16 (4) |
| Tamano del fichero | 2,044 GB (Q2_K imatrix) |
| Tamano del repo | 2,0 GB |
| Modelo base | empero-ai/Qwen3.8-4B-Distill-GGUF (relacion: quantized) |

## Arquitectura y entrenamiento

La arquitectura es una hibrida de tipo transformer con capas Gated DeltaNet intercaladas: por cada capa de atencion completa hay tres capas Gated DeltaNet, un diseno de atencion lineal recurrente que reduce el coste de contexto largo. El modelo tiene 33 capas, embedding de 2560 dimensiones y 16 cabezas de atencion con 4 cabezas KV. Esta estructura exige un build reciente de llama.cpp con soporte de Qwen3.5 / Gated DeltaNet; builds antiguos fallan al cargar la arquitectura.

El entrenamiento original es una destilacion de parametros completos de Qwen3.8 2.4T A95B (un modelo MoE de 2,4 billones de parametros totales y 95B activos) hacia la arquitectura Qwen3.5-4B. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; esa informacion no esta disponible en la documentacion proporcionada. La cuantizacion Q2_K se genero con pesos de calibracion derivados de `imatrix.dat`, calculado sobre un dataset de calibracion diverso en ingles de aproximadamente 4.900 fragmentos, partiendo de los pesos de referencia `Qwen3.8-4B-BF16.gguf`. La innovacion tecnica destacable de esta ficha es precisamente el uso de matriz de importancia para mitigar la perdida de calidad en una cuantizacion de 2 bits.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat embebida en el fichero GGUF.
- Razonamiento explicito: cada respuesta abre con un bloque de etiquetas think, por lo que es un modelo de razonamiento y requiere presupuesto de tokens generosos.
- Razonamiento multi-paso y cadenas largas, aunque con degradacion notable en Q2_K segun advierte el autor.
- Capacidad de contexto largo: ventana declarada de 262.144 tokens, aprovechable en la practica solo con suficiente memoria.
- Integracion con runtimes GGUF estandar: llama.cpp, Ollama, LM Studio, Jan y KoboldCpp.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Vision y audio: no disponible.
- Capacidades multilingues: limitadas al ingles segun la metadata.

## Casos de uso

- Prototipado en portatiles con GPU de gama baja: el fichero de 2,044 GB permite cargar el modelo en unos 2,5 GB de VRAM, lo que habilita pruebas de razonamiento en equipos sin GPU dedicada de gama alta.
- Evaluacion de arquitecturas hibridas Gated DeltaNet: util para investigadores que quieran medir el comportamiento de un modelo con atencion lineal en llama.cpp sin descargar los pesos BF16 completos.
- Generacion de texto en dispositivos con restricciones de memoria: entornos embebidos o contenedores con limites estrictos de RAM donde un modelo de 4B en Q4 no cabe.
- Experimentacion con destilacion: sirve como referencia practica de como se degrada un modelo destilado al cuantizarlo a 2 bits, comparando contra el repo base Q4_K_M.
- Pruebas de plantillas de chat y sampling: validar la configuracion recomendada (temperature 0,6, top_p 0,95, top_k 20) en pipelines de generacion antes de invertir en cuantizaciones mayores.
- Educacion y demostraciones: ejecutar un modelo de razonamiento con etiquetas think en talleres o demos locales sin infraestructura cloud.
- No recomendado para produccion con requisitos de calidad: la propia model card desaconseja Q2_K cuando la memoria no es la restriccion principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite los resultados completos a la model card principal de empero-ai/Qwen3.8-4B, que no forma parte de los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5 GB con contexto modesto para el fichero Q2_K de 2,044 GB.
- Contexto largo: la ventana de 262.144 tokens no es viable en consumer; el consumo de KV cache crece con el contexto y excede con rapidez los 2,5 GB base.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060) para contexto corto; A100 o H100 solo si se necesita contexto muy largo o batched inference.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas, y tambien en CPU con 4 GB de RAM libre.
- Opciones de despliegue: llama.cpp (obligatorio build reciente con soporte Qwen3.5 / Gated DeltaNet), Ollama, LM Studio, Jan, KoboldCpp.
- Latencia y throughput: no disponibles; dependen del hardware y del contexto. El coste por token sera bajo en GPU consumer por el tamano reducido del fichero, pero la decodificacion de cadenas de razonamiento largas incrementa la latencia percibida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovaAI6868/Qwen3.8-4B-Distill-GGUF-Q2_K | ~4,3B | 262.144 | Q2_K imatrix (2,044 GB) | novaai6868-custom (comercial de pago) | Hugging Face, 95 descargas |
| empero-ai/Qwen3.8-4B-Distill-GGUF | ~4,3B | 262.144 | Q4_K_M y superiores | segun repo base (no disponible en detalle) | Hugging Face |
| Qwen/Qwen3.5-4B | ~4B | no disponible | BF16 y GGUF de la comunidad | Apache-2.0 | Hugging Face |

La comparativa directa con alternativas de la misma categoria (por ejemplo, otros modelos de razonamiento de 4B en GGUF) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion Q2_K: perdida de calidad notable frente a Q4_K_M y superiores, especialmente en cadenas de razonamiento largas; el autor lo advierte explicitamente.
- Solo ingles: la metadata declara unicamente `en`; no se garantiza calidad en castellano ni en otros idiomas.
- Licencia restrictiva: la licencia novaai6868-custom permite uso personal y no comercial gratuito, pero el uso comercial exige licencia de pago (contacto novaweb6868@outlook.com). Los pesos fuente subyacentes siguen bajo Apache-2.0 en los repositorios upstream, lo que conviene verificar antes de cualquier uso comercial.
- Riesgo de alucinacion: inherente a modelos de razonamiento destilados y agravado por la cuantizacion a 2 bits; no se han publicado evaluaciones de fiabilidad.
- Dependencia de runtime: requiere un build reciente de llama.cpp con soporte Qwen3.5 / Gated DeltaNet; builds antiguos no cargan el modelo.
- Contexto declarado vs. contexto practico: los 262.144 tokens no son alcanzables con 2,5 GB de VRAM; el contexto efectivo dependera del hardware.
- Sesgos: no se han publicado analisis de sesgos en la informacion disponible.
- Madurez del proyecto: 95 descargas y 1 like en el momento de la consulta; autor individual sin historial verificable de publicaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NovaAI6868/Qwen3.8-4B-Distill-GGUF-Q2_K
- Modelo base (cuantizaciones superiores): https://huggingface.co/empero-ai/Qwen3.8-4B-Distill-GGUF
- Model card principal del modelo fuente: https://huggingface.co/empero-ai/Qwen3.8-4B
- Arquitectura base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Sitio de Empero: https://empero.org
- Licencia del repositorio: https://huggingface.co/NovaAI6868/Qwen3.8-4B-Distill-GGUF-Q2_K/blob/main/LICENSE
