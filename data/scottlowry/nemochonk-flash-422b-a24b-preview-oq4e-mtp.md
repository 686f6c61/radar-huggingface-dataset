# scottlowry/NemoChonk-Flash-422B-A24B-Preview-oQ4e-mtp

## Resumen

NemoChonk-Flash-422B-A24B-Preview-oQ4e-mtp es un checkpoint cuantizado de forma mixta mediante la herramienta oQ (oMLX v0.8.9) y publicado en Hugging Face por el usuario scottlowry. El modelo base se identifica en las etiquetas del repositorio como Mistral Large 5, con un total de 435,472 mil millones de pesos lógicos repartidos entre el modelo de lenguaje (422,235B), una torre de visión (1,697B) y una cabeza MTP (*multi-token prediction*, 11,540B). La etiqueta A24B del nombre comercial sugiere una arquitectura de mezcla de expertos con unos 24.000 millones de parámetros activos, aunque el repositorio no detalla esa configuración.

El interés técnico principal reside en el esquema de cuantización mixta: el 95,79 % de los pesos se almacenan en MXFP4 con grupos de 32, el 3,77 % en cuantización afín de 8 bits con grupos de 64 y el 0,44 % permanece en BF16, lo que da una media efectiva de 4,462 bits por peso y reduce el almacenamiento total a 226,198 GiB (242,878 GB) en el repositorio. Incluye además una cabeza MTP para decodificación especulativa, orientada a reducir la latencia autoregresiva.

Es relevante porque permite ejecutar un modelo de escala 422B/24B activos en Apple Silicon mediante MLX, un escenario antes inviable en equipos de escritorio. La publicación es un *preview* con 0 descargas y 0 *likes* en el momento de la consulta, sin licencia ni idiomas declarados, por lo que debe tratarse como material experimental y no como un artefacto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (etiqueta `mistral_large5`; configuracion de expertos y atencion no disponible) |
| Parametros totales | 435,472B logicos (422,235B en LM, 1,697B en vision, 11,540B en cabeza MTP) |
| Parametros activos | No especificado en el repositorio (el nombre indica ~24B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: MXFP4 con grupos de 32 (95,792 % de los pesos), afín 8-bit con grupos de 64 (3,767 %), BF16 (0,441 %); media efectiva 4,462 bits/peso |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors en formato MLX (biblioteca `mlx`, etiquetas `oq`, `quantized`, `mtp`, `4-bit`) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion disponible. Lo unico documentado es la estructura resultante de la cuantizacion. El repositorio etiqueta el modelo como `mistral_large5`, lo que indica que se trata de una cuantizacion de Mistral Large 5, modelo de mezcla de expertos; el sufijo `A24B` apunta a unos 24.000 millones de parametros activos, pero no hay configuracion (`config.json`) ni detalle de numero de expertos, top-k o funcion de enrutamiento en el material proporcionado.

La innovacion tecnica destacable es la cuantizacion mixta de precision: la herramienta oQ (oMLX v0.8.9) almacena las matrices dominantes en MXFP4 (bloques de 32 elementos con escala compartida en FP4), preserva un 3,767 % de los pesos en afín 8-bit (bloques de 64) y deja un 0,441 % en BF16, presumiblemente para capas sensibles como embeddings, normalizaciones o la cabeza de salida. El resultado son 226,198 GiB de almacenamiento para 435,472B de pesos logicos. La cabeza MTP de 11,540B (2,65 % de los pesos logicos, 5,900 GiB) implementa *multi-token prediction* para decodificacion especulativa: predice varios tokens por paso y el modelo verifica esas propuestas, reduciendo el numero de pasos de decodificacion en modelos grandes. No se dispone de datos sobre arquitectura de atencion (GQA, ventana deslizante), posicionamiento o funcion de activacion.

## Capacidades

- Generacion de texto autoregresiva, con cabeza MTP para decodificacion especulativa y mayor throughput por paso.
- Comprension visual: el checkpoint incluye una torre de vision (1,697B de parametros), por lo que cabe esperar soporte de imagen-texto, aunque la interfaz y el formato de prompt no estan documentados.
- Razonamiento y trabajo con codigo: heredados del modelo base, pero sin evaluacion publicada en este repositorio.
- Multilingue: se desconoce la cobertura; no hay campo de idiomas en la ficha de Hugging Face.
- Tool calling / function calling y uso agente: no documentados.
- Modo de razonamiento explicito: no documentado; no se menciona el uso de etiquetas think en la model card.
- No se reportan capacidades de audio, vision de video ni salidas estructuradas garantizadas.

## Casos de uso

- Ejecucion local de un modelo de escala 422B en Apple Silicon: el formato MLX y los 226,198 GiB en disco permiten cargarlo en un Mac Studio de gama alta, algo inviable en FP16 (unos 870 GiB solo para pesos), lo que resulta idoneo para prototipado offline sin GPU de centro de datos.
- Servicio de chat interno en red aislada: con la torre de vision y la cabeza MTP se puede montar un asistente conversacional multimodal con razonamiento y baja latencia de decodificacion sobre hardware propio, sin enviar datos a terceros.
- Descarga probabilistica con decodificacion especulativa: la cabeza MTP de 5,900 GiB permite desplegar un especulador nativo junto al modelo principal, util en tareas de generacion larga (documentacion tecnica, resumenes) donde la latencia por token es critica.
- Analisis de documentos con imagenes: informes escaneados, capturas de paneles o graficos para extraccion de datos y redaccion de resumenes, aprovechando la entrada visual del checkpoint.
- Evaluacion comparativa de cuantizacion mixta: investigadores que midan la perdida de calidad de MXFP4 + bloque de 8 bits frente a BF16 o a cuantizaciones homogeneas de 4 bits, usando este checkpoint como sujeto experimental controlado.
- Asistente de programacion local para equipos que no pueden subir codigo a la nube: el checkpoint cabe en un solo nodo de escritorio y puede integrarse via MLX en scripts de edicion y revision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unificada estimada para el peso del modelo: 226,198 GiB en disco. La carga completa suele requerir al menos 15-25 % adicional para buffers de computo y overhead del runtime, por lo que se situa cerca de los 250-280 GiB de memoria unificada.
- Encaje real: solo en Apple Silicon de gama muy alta (Mac Studio con 256 GB o 512 GB de memoria unificada, o multiples nodos con MLX distribuido); no cabe en placas consumer ni en A100 80GB / H100 80GB individuales.
- GPU recomendadas: ninguna soportada oficialmente; el repositorio declara la biblioteca `mlx`, propia de Apple. Para CUDA habria que reconvertir los pesos desde el esquema oQ, lo que no esta documentado.
- Opciones de despliegue: MLX y oMLX (oQ v0.8.9 o superior). No hay artefactos GGUF, TensorRT-LLM ni vLLM; su uso con llama.cpp, Ollama o TGI no es directo.
- Latencia y throughput estimados: no disponibles. La cabeza MTP deberia mejorar tokens por paso, pero no hay mediciones publicadas.
- Cuantizaciones disponibles: unicamente la mixta de 4,462 bits/peso de este repositorio; no se ofrecen variantes de 8 bits o FP16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion en el repo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-oQ4e-mtp | 435,472B logicos (~24B activos segun nombre) | No disponible | Mixta MXFP4/afín 8-bit/BF16, 4,462 bits/peso | MLX safetensors | No disponible | Publicado por scottlowry; 0 descargas |
| Mistral Large 5 (modelo base) | No disponible en el material | No disponible | Original en BF16 | Original | No disponible | GGUF y MLX 4-bit convencionales |

No se dispone de informacion en el repositorio sobre pesos originales, mediciones de calidad ni disponibilidad de cuantizaciones alternativas, por lo que no es posible comparar rendimiento con los artefactos de referencia.

## Limitaciones y advertencias

- Cuantizacion agresiva: el 95,792 % de los pesos esta en MXFP4; se espera degradacion medible en razonamiento numerico, codigo y en el uso de la cabeza MTP frente a BF16, sin evaluacion publicada que la cuantifique.
- Es un *preview*: el propio nombre lo declara; no hay garantia de estabilidad ni de continuidad del repositorio.
- Licencia no declarada: sin terminos de uso, no es legalmente seguro utilizarlo en produccion ni comercialmente; hay que consultar la licencia del modelo base (Mistral Large 5) antes de adoptarlo.
- Idiomas no documentados: no se puede asumir un rendimiento multilingue correcto en castellano sin evaluacion propia.
- Contexto no documentado: los requisitos de memoria de la cache KV para contextos largos en un modelo de este tamano pueden consumir decenas de GiB adicionales.
- Riesgo de alucinacion y sesgos: propios del modelo base, desconocidos por falta de model card original y de evaluaciones de seguridad.
- Limitacion de plataforma: la dependencia de MLX reduce las opciones a macOS y a bibliotecas de la misma familia; el uso en CUDA no esta soportado en este repositorio.
- Cabeza MTP no verificada: sin pruebas de aceptacion del especulador, el beneficio de latencia puede ser inferior al esperado o depender de tareas.
- Almacenamiento: 242,9 GB en el repositorio de Hugging Face, lo que exige soporte de descarga y disco local de al menos 250 GB.

## Enlaces

- Hugging Face: https://huggingface.co/scottlowry/NemoChonk-Flash-422B-A24B-Preview-oQ4e-mtp
- Repositorio de la herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
