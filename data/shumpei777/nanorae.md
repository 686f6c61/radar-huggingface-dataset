# shumpei777/nanoRAE

## Resumen

nanoRAE es un repositorio de pesos preentrenados que reproduce a pequeña escala los Diffusion Transformers con Representation Autoencoders (RAE) descritos en el artículo arXiv:2510.11690, entrenados sobre CIFAR-10 y CIFAR-100. Lo publica el autor shumpei777 (vinculado al repositorio GitHub shumpei-takezaki/nanoRAE) y su propósito es servir de referencia reproducible para investigar la combinación de autoencoders de representación basados en DINOv2 con modelos de difusión tipo DiT y LightningDiT.

El paquete no es un modelo de lenguaje, sino un conjunto de componentes para generación de imágenes a baja resolución: codificadores DINOv2 ViT-Tiny/4 y ViT-S/4 entrenados desde cero con nanoDINO, decodificadores de etapa 1 (ViT-B, ViT-L y ViT-XL, con y sin discriminador GAN), estadísticas de normalización y de FID, y modelos de difusión de etapa 2 (DiT-DH, LightningDiT, variantes con RJF, RFM, x-prediction, AutoGuidance y REPA Guidance). El mejor resultado declarado es un FID de 4.05 sobre 50.000 muestras sin CFG con el modelo DiTDH-S-h512-xpred-IG-K11.

Su relevancia es metodológica: demuestra que es posible entrenar de principio a fin, con recursos modestos y sobre CIFAR, un pipeline RAE completo (codificador congelado, decodificador y difusión latente), y publica los pesos y las estadísticas necesarias para reproducir las métricas. El repositorio ocupa 21,5 GB y se distribuye bajo licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Autoencoder de representación (RAE): codificador DINOv2 ViT (Tiny/4 o S/4) + decodificador ViT (B/L/XL) + modelo de difusión latente DiT-DH o LightningDiT |
| Parámetros totales | No disponible de forma agregada; por componente: DiT-DH-Ti 18,5 M; DiT-DH-S con cabeza de 512 y con cabeza de 2048; codificadores de 22 MB (Tiny) y 85 MB (S); decodificadores de 0,3 GB (ViT-B), 1,2 GB (ViT-L) y 1,7 GB (ViT-XL) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantización | No disponible; los pesos se publican en precisión de entrenamiento en formato PyTorch (.pt) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt); estadísticas FID en .npz |

## Arquitectura y entrenamiento

El pipeline sigue el esquema RAE: un codificador DINOv2 ViT congelado (ViT-Tiny/4 o ViT-S/4, entrenado desde cero en cada dataset con nanoDINO) proyecta las imágenes de CIFAR a un espacio latente normalizado por canal y posición; un decodificador ViT (B, L o XL) reconstruye la imagen desde ese latente, opcionalmente con un discriminador GAN cuya columna vertebral es un DINO v1 ViT-Tiny/4 congelado. La etapa 2 entrena un modelo de difusión sobre el latente del codificador, con variantes DiT-DH (cabeza de 512 o 2048 dimensiones, con o sin time shift), LightningDiT-S/1 y LightningDiT-Ti/1, y con objetivos alternativos: predicción de velocidad, x-prediction, RJF (R = 18 por defecto, con radio de esfera configurable mediante `transport.params.sphere_radius`) y RFM.

Los modelos de etapa 2 se entrenaron 2000 épocas con EMA y se evalúan con FID sobre 50.000 muestras sin CFG. Se incluyen además guías débiles de 80 épocas para AutoGuidance (peso w entre 1,42 y 1,5) y variantes con REPA Guidance, donde el modelo incorpora una cabeza REPA tras el bloque 4 del cuerpo y se autoguía; las variantes K4 y K11 usan salidas de las capas 4 y 11 del codificador, con estadísticas de normalización específicas (`normalization_stats_k4.pt`, `normalization_stats_k11.pt`). La referencia FID se calcula con Inception-v3 compatible de torch-fidelity (2048 dimensiones) sobre las 50.000 imágenes de entrenamiento de CIFAR-10.

## Capacidades

- Generación de imágenes de 32x32 sobre CIFAR-10 y CIFAR-100 mediante difusión latente en el espacio de representación DINOv2.
- Codificación y reconstrucción de imágenes con autoencoders de representación (etapa 1), con métricas rFID publicadas por configuración.
- Muestreo con distintos objetivos de transporte: predicción de velocidad, x-prediction, RJF y RFM.
- Guiado de muestreo mediante AutoGuidance (modelo fuerte más guía débil) y REPA Guidance (autoguiado con cabeza REPA).
- Evaluación reproducible de FID con estadísticas de referencia incluidas (entrenamiento y test de CIFAR-10).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, soporte de agentes ni capacidades multilingües.

## Casos de uso

- Reproducción de investigación en RAE: el paquete permite reproducir los FID declarados (desde 13,59 hasta 4,05) cargando los pesos de etapa 1 y etapa 2 con las configuraciones indicadas, útil para validar implementaciones propias del artículo arXiv:2510.11690.
- Estudio de objetivos de difusión en latente: comparar RJF, RFM, x-prediction y predicción de velocidad sobre el mismo codificador y decodificador, con FID de referencia ya calculado (por ejemplo, 6,81 con RJF frente a 7,94 del modelo base DiTDH-S-h512).
- Experimentos de guiado sin clasificador: evaluar AutoGuidance (FID 6,07 con LightningDiT-S-RJF-AG) y REPA Guidance (FID 4,05 con DiTDH-S-h512-xpred-IG-K11) como alternativas a CFG en modelos pequeños.
- Docencia y prototipado en generación de imágenes: el tamaño reducido de los modelos de etapa 2 (0,03 a 0,8 GB) y de los codificadores (22 a 85 MB) permite ejecutar el pipeline completo en una GPU de consumo para demostraciones de difusión latente.
- Análisis de decodificadores: comparar ViT-B, ViT-L y ViT-XL en etapa 1 con rFID de 5,51, 5,15 y 5,25 (sin GAN) o 6,57, 5,80 y 5,71 (con GAN), y estudiar el efecto de la aumentación de ruido (4,22 sin ruido frente a 5,71 con ruido en ViT-XL con GAN).
- Investigación sobre representaciones DINOv2 a poca profundidad: las variantes K4 y K11 permiten estudiar cómo afecta la profundidad de la salida del codificador al rendimiento (rFID 3,89 y 2,34 en etapa 1; FID 4,23 y 4,05 con REPA Guidance).
- Base para extensiones a otros datasets: al incluir codificadores y estadísticas de normalización separados, el repositorio sirve como punto de partida para sustituir CIFAR por otros conjuntos de baja resolución.

## Benchmarks y rendimiento

Resultados declarados en la model card (FID sobre 50.000 muestras sin CFG para etapa 2; rFID para etapa 1):

| Componente | Configuración | Métrica | Valor |
|---|---|---|---|
| Etapa 1 | Tiny + ViT-B, sin GAN, con ruido | rFID | 5,51 |
| Etapa 1 | Tiny + ViT-B, con GAN, con ruido | rFID | 6,57 |
| Etapa 1 | Tiny + ViT-L, sin GAN, con ruido | rFID | 5,15 |
| Etapa 1 | Tiny + ViT-XL, sin GAN, con ruido | rFID | 5,25 |
| Etapa 1 | Tiny + ViT-XL, con GAN, sin ruido | rFID | 4,22 |
| Etapa 1 | Tiny 4 capas + ViT-XL, con GAN | rFID | 3,89 |
| Etapa 1 | Tiny 11 capas + ViT-XL, con GAN | rFID | 2,34 |
| Etapa 1 | S + ViT-XL, con GAN | rFID | 3,71 |
| Etapa 2 | DiTDH-S-h512 (por defecto) | FID | 7,94 |
| Etapa 2 | LightningDiT-S | FID | 8,70 |
| Etapa 2 | DiTDH-S-h512-noshift | FID | 9,01 |
| Etapa 2 | DiTDH-Ti (18,5 M) | FID | 9,64 |
| Etapa 2 | DiTDH-S (cabeza 2048) | FID | 13,59 |
| Etapa 2 | DiTDH-S-h512-RJF (R = 18) | FID | 6,81 |
| Etapa 2 | LightningDiT-S-RJF (R = 18) | FID | 6,97 |
| Etapa 2 | LightningDiT-Ti-RJF (R = 18) | FID | 9,22 |
| Etapa 2 | LightningDiT-S-RFM (R = 18) | FID | 7,09 |
| Etapa 2 | LightningDiT-Ti-RFM (R = 18) | FID | 9,41 |
| Etapa 2 | DiTDH-S-h512-xpred | FID | 8,22 |
| AutoGuidance | DiTDH-S-h512-AG (w = 1,42) | FID | 6,48 |
| AutoGuidance | DiTDH-S-h512-RJF-AG (w = 1,5) | FID | 6,31 |
| AutoGuidance | LightningDiT-S-RJF-AG (w = 1,5) | FID | 6,07 |
| AutoGuidance | LightningDiT-S-RFM-AG (w = 1,5) | FID | 6,11 |
| REPA Guidance | DiTDH-S-h512-xpred-IG-K11 (w = 2,5) | FID | 4,05 |
| REPA Guidance | DiTDH-S-h512-xpred-IG-K4 (w = 3,0) | FID | 4,23 |
| REPA Guidance | DiTDH-S-h512-xpred-IG (w = 3,0) | FID | 4,70 |
| REPA Guidance | DiTDH-S-h512-vpred-IG (w = 2,5) | FID | 5,45 |

La model card indica además que la configuración `DiTDH-S-h512-nonoise` decodifica el modelo por defecto con `stage1/decoder_vitxl_gan_nonoise.pt` y obtiene FID 10,45.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Por tamaños de fichero, los modelos de etapa 2 ocupan entre 0,03 GB (LightningDiT-Ti) y 0,8 GB (DiTDH-S con cabeza 2048); los codificadores entre 22 y 85 MB; los decodificadores entre 0,3 y 1,7 GB. El conjunto completo del repositorio son 21,5 GB en disco.
- GPU recomendadas: no disponibles. Dado el tamaño de los componentes, cualquier GPU con al menos unos pocos GB de VRAM debería poder cargar las configuraciones más pequeñas; no se especifican modelos concretos.
- GPU de consumo: no se indica compatibilidad explícita, pero los tamaños de los modelos de etapa 2 (inferiores a 1 GB) son compatibles con GPU de consumo en principio.
- Opciones de despliegue: no disponibles; el repositorio se distribuye como pesos PyTorch (.pt) para cargar con código propio del repositorio GitHub nanoRAE. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la información disponible. Como referencia interna, el propio repositorio compara sus variantes entre sí (por ejemplo, DiTDH-S-h512 con FID 7,94 frente a LightningDiT-S con 8,70, o DiTDH-S-h512-xpred-IG-K11 con 4,05 frente a DiTDH-S-h512-RJF con 6,81). No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; cualquier uso fuera de generación de imágenes de 32x32 es inadecuado.
- Entrenado exclusivamente sobre CIFAR-10 y CIFAR-100; no se ha validado en otros datasets ni resoluciones.
- Los resultados de FID se han medido sin CFG y con estadísticas Inception-v3 compatibles de torch-fidelity; no son directamente comparables con cifras publicadas con otros evaluadores.
- Las guías de AutoGuidance son ejecuciones cortas de 80 épocas y requieren descargar además el modelo fuerte correspondiente.
- El paquete incluye múltiples configuraciones y ficheros de estadísticas; usar la combinación incorrecta (por ejemplo, decodificador K4/K11 con estadísticas por defecto) produce resultados inconsistentes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- Licencia MIT: permite uso comercial y modificación con atribución y sin garantía; no se indican restricciones adicionales.
- No se documentan sesgos, tasas de alucinación ni comportamiento multilingüe porque no aplican a este tipo de modelo.

## Enlaces

- Hugging Face: https://huggingface.co/shumpei777/nanoRAE
- Repositorio GitHub nanoRAE: https://github.com/shumpei-takezaki/nanoRAE
- Repositorio GitHub nanoDINO: https://github.com/shumpei-takezaki/nanoDINO
- Artículo arXiv (Diffusion Transformers with Representation Autoencoders): https://arxiv.org/abs/2510.11690
