# WaveCut/NemoChonk-Nano-95B-A7B-Uncensored-MXFP4-NInfer-all

## Resumen
NemoChonk-Nano-95B-A7B-Uncensored-MXFP4-NInfer-all es un checkpoint cuantizado en formato propietario NInfer v4 del modelo multimodal NemoChonk Nano 95B-A7B Uncensored, derivado a su vez de Mistral 5 Nano Preview. Lo publica el usuario WaveCut, mientras que la variante "uncensored" fue producida por OpenUncensored modificando 72 tensores densos en los bloques 8 a 35 para reducir rechazos. Es un modelo de arquitectura Mixture of Experts (MoE) con 95,2 mil millones de parametros totales y 6,7 mil millones activos por token.

El fichero empaqueta los pesos en MXFP4 (expertos enrutados a 4 bits con escala E8M0), conserva los tensores BF16 y FP32 en su precision original e incluye el tokenizador Tekken v15, la plantilla de chat, el codificador de imagen Pixtral y un drafter MTP para decodificacion especulativa. Su relevancia practica es que permite ejecutar un MoE de ~95B en una unica GPU NVIDIA manteniendo los expertos enrutados en RAM del host o en SSD, gracias al motor NInfer-all.

Es un artefacto muy especializado: solo funciona con el runtime NInfer-all (version 2026-12-17.4 o posterior), no es compatible con llama.cpp, vLLM ni Ollama, y su licencia es la licencia abierta del ecosistema Mistral 5, no una licencia permisiva generica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision) con codificador Pixtral y drafter MTP |
| Parametros totales | 95,2 mil millones |
| Parametros activos | 6,7 mil millones por token |
| Longitud de contexto | 1 millon de tokens declarados en el modelo fuente; limitada en la practica por hardware y cache |
| Tipos de cuantizacion | MXFP4 para expertos enrutados (4 bits, escala E8M0); BF16 y FP32 para el resto de tensores |
| Idiomas soportados | no disponible (la model card no detalla la lista de idiomas) |
| Licencia | mistral-5-ecosystem-open-weight-license (campo `license: other`) |
| Formato de pesos | `.ninfer` v4 propietario de NInfer-all (58,95 GiB); repo de 63,3 GB |
| Libreria / runtime | ninfer (NInfer-all 2026-12-17.4 o superior) |
| Pipeline | image-text-to-text |
| Modelo base | OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored |
| Modo de razonamiento | `--reasoning-effort` con valores low, high (por defecto) y max |

## Arquitectura y entrenamiento
El modelo es un Mixture of Experts multimodal derivado de Mistral 5 Nano Preview. Cada bloque mantiene los 32 codigos de 4 bits originales de los expertos enrutados junto con su escala E8M0; el conversor a NInfer reorganiza el orden de los nibbles empaquetados para adaptarse al motor. Los tensores BF16 y FP32 se preservan sin cambios de precision. El fichero incorpora Tekken v15 como tokenizador, una plantilla de chat, el codificador de imagen Pixtral y un drafter MTP (multi-token prediction) para decodificacion especulativa.

La variante Uncensored proviene de OpenUncensored, que segun la model card modifico 72 tensores densos en los bloques 8 a 35 para reducir la tasa de rechazos. Los cuatro shards de pesos ya contienen esos cambios, sin necesidad de adaptador separado. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades
- Generacion de texto y razonamiento con niveles de esfuerzo configurables (low, high, max).
- Procesamiento de imagenes mediante el codificador Pixtral, activado con `--vision --vision-residency resident` y un fichero de mensajes; anade 3,1 GiB de pesos y espacio de trabajo.
- Decodificacion especulativa con el drafter MTP embebido (`--spec mtp --draft-tokens 3`) y propuestas por coincidencia de n-gramas (`--lookup-ngram`).
- Ejecucion en una unica GPU NVIDIA con residencia de expertos configurable: host (RAM fijada), disk (SSD local) o dispositivo completo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponibles en la build 2026-12-17.4 (la model card indica explicitamente que las llamadas a herramientas no estan soportadas).
- Entrada de video: no disponible en esta build.
- Modo de razonamiento con etiquetas think gestionado por el parametro `--reasoning-effort`.

## Casos de uso
- Inferencia local de un MoE de ~95B en una sola GPU: con `--expert-residency host` el modelo fija unos 9,3 GiB de pesos en GPU y mantiene 44,6 GiB de expertos enrutados en RAM fijada, lo que permite servir un modelo de gran tamano en equipos con una unica GPU y mucha memoria de sistema.
- Analisis de imagenes con texto: activando `--vision --vision-residency resident` se pueden enviar mensajes con imagenes para tareas de descripcion, extraccion de informacion o respuesta a preguntas visuales, con el coste adicional de 3,1 GiB de pesos.
- Generacion de texto con control de esfuerzo de razonamiento: usar `--reasoning-effort low` para respuestas rapidas y `high` o `max` para tareas que requieren cadenas de razonamiento mas largas, ajustando latencia frente a calidad.
- Despliegue en entornos con RAM limitada: con `--expert-residency disk` sobre SSD local rapido se puede ejecutar el modelo en maquinas sin 45 GiB de RAM libre, aceptando el coste de transferencia desde disco.
- Aceleracion de generacion con decodificacion especulativa: el drafter MTP embebido (`--spec mtp --draft-tokens 3`) y `--lookup-ngram` reducen el numero de pasos de decodificacion en tareas con patrones repetitivos o copia de contexto.
- Experimentacion con modelos sin filtros de rechazo: para investigadores que necesitan estudiar el comportamiento de modelos abliterated y comparar tasas de rechazo frente al modelo base Mistral 5 Nano Preview.
- Contenedores reproducibles: la imagen `ghcr.io/iamwavecut/ninfer-all` permite desplegar el modelo en Linux o Windows con una version fijada del runtime.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM para pesos de texto en modo host: aproximadamente 9,3 GiB fijos en GPU, mas 44,6 GiB de expertos enrutados en RAM fijada del sistema.
- VRAM para colocacion completa en dispositivo: aproximadamente 53,9 GiB solo para los pesos de texto.
- Vision: anade 3,1 GiB de pesos y espacio de trabajo de imagen.
- RAM del host: se debe dejar margen para el sistema operativo, activaciones, cache KV, transferencias de expertos y cache del dispositivo; con menos RAM usar `--expert-residency disk` sobre SSD local rapido.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; la build 2026-12-17.4 soporta una unica GPU NVIDIA.
- Cabe en GPU de consumo: no disponible como dato explicito; la colocacion completa (~53,9 GiB) excede la VRAM de cualquier GPU de consumo actual, por lo que en la practica requiere el modo host o disk.
- Opciones de despliegue: exclusivamente NInfer-all (binarios Linux/Windows, imagen Docker `ghcr.io/iamwavecut/ninfer-all`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Runtime |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-MXFP4-NInfer-all | 95,2B | 6,7B | 1M (declarado) | mistral-5-ecosystem-open-weight-license | NInfer-all |
| Mistral 5 Nano Preview (original) | 95,2B | 6,7B | 1M (declarado) | licencia Mistral 5 | NInfer-all (version Preview MXFP4 publicada por WaveCut) |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95,2B | 6,7B | 1M (declarado) | no disponible en la informacion | pesos MXFP4, configuracion y tokenizador |

La diferencia principal frente al original es la modificacion de 72 tensores densos en los bloques 8 a 35 para reducir rechazos, y frente al checkpoint de OpenUncensored, el empaquetado en un unico fichero `.ninfer` v4 con tokenizador, plantilla de chat, codificador Pixtral y drafter MTP integrados.

## Limitaciones y advertencias
- El modelo puede producir respuestas inseguras o inexactas; la propia model card lo advierte explicitamente tras la modificacion uncensored.
- La modificacion abliterated reduce los rechazos, lo que implica mayor riesgo de contenido danino o inapropiado en produccion.
- Dependencia total del runtime NInfer-all: no es portable a otros motores de inferencia.
- Tool calling y entrada de video no estan disponibles en la build 2026-12-17.4.
- El contexto de 1M tokens es una especificacion del modelo fuente; en la practica lo limitan el hardware y la capacidad de cache.
- La licencia `mistral-5-ecosystem-open-weight-license` no es una licencia permisiva generica; hay que revisar sus terminos antes de uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria publicada.
- La lista de idiomas soportados no esta documentada en la informacion disponible.
- El autor del runtime solicita patrocinio para cubrir el coste de alquiler de GPU, lo que puede afectar a la sostenibilidad del proyecto.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-Uncensored-MXFP4-NInfer-all
- Modelo base (OpenUncensored): https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Pesos, configuracion y tokenizador del modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored/tree/main
- Modelo original Mistral 5 Nano Preview: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Version Preview en NInfer v4: https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer-all
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Guia de NemoChonk Nano para texto, imagenes, MTP y colocacion de expertos: https://iamwavecut.github.io/ninfer-all/docs/mistral5.html
- Contacto para patrocinio: https://selit.ski/#contact
