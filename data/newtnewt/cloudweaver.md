# NewtNewt/CloudWeaver

## Resumen

CloudWeaver es un modelo generativo de reconstruccion 3D de nubes a partir de una unica imagen de satelite. Lo desarrolla NewtNewt (autoria del paper: Paul Borne Pons, Kara D. Lamb, Mikolaj Czerkawski, Odran Sourdeval y Loic Landrieu) y se publica en 2026 con licencia MIT. Resuelve un problema de teledeteccion: dada una imagen SEVIRI de unos 768 x 768 km, muestrea el contenido de hielo de las nubes en volumen, hasta 19 km de altitud.

Tecnicamente es un modelo de *flow matching* condicional que opera sobre "cortinas" verticales (curtains) de 1 pixel de ancho, que es exactamente lo que observan los instrumentos activos (radar y lidar en orbita, tipo CloudSat). En inferencia ensambla un volumen 3D a partir de cortinas que se intersectan, de modo que cada muestra produce una reconstruccion plausible y diferente. No es un LLM ni un modelo de vision-lenguaje: es un modelo generativo de imagenes cientificas.

Su relevancia reside en la generacion de estructura vertical de nubes a partir de sensores pasivos (SEVIRI en MSG), donde no hay observacion directa de la dimension vertical, con un unico checkpoint de 249 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching condicional sobre cortinas verticales (condicionador + denoiser) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (imagen de 768 x 768 km; altitud hasta 19 km) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en punto flotante de 249 MB) |
| Idiomas soportados | no aplica (modelo de teledeteccion, sin entrada de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`); checkpoint `cloudweaver_fdl.pt` de 249 MB |
| Dataset de entrenamiento | FDL 3D-clouds (MSG/SEVIRI) |
| Entrada | Una imagen SEVIRI de ~768 x 768 km |
| Salida | Volumen 3D de contenido de hielo de nubes hasta 19 km |

## Arquitectura y entrenamiento

CloudWeaver es un modelo de flow matching condicional formulado sobre cortinas verticales de 1 pixel de ancho. La logica es coherente con la disponibilidad de datos: los unicos perfiles verticales de nubes reales provienen de radar y lidar a bordo de satelites, que muestrean precisamente cortinas de un pixel. El modelo aprende a muestrear la cortina vertical condicionada por la imagen SEVIRI, y en inferencia combina cortinas intersectadas para construir un volumen 3D completo.

El checkpoint publicado (`cloudweaver_fdl.pt`, 249 MB) corresponde a los pesos EMA de 39 epocas de entrenamiento del condicionador y el denoiser sobre el dataset FDL 3D-clouds (MSG/SEVIRI). El muestreo por defecto segun el paper es euler con 10 pasos. El repositorio ofrece ademas inferencia sobre volumenes 3D completos y disco completo, evaluacion y entrenamiento. No se dispone de informacion sobre volumen de tokens equivalentes, composicion del dataset, uso de RLHF/DPO ni innovaciones adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion generativa de volumenes 3D de contenido de hielo de nubes a partir de una sola imagen de satelite SEVIRI.
- Muestreo probabilistico: cada muestra es una reconstruccion 3D plausible distinta, util para estimar incertidumbre.
- Reconstruccion vertical hasta 19 km de altitud.
- Inferencia sobre volumenes 3D completos y sobre disco completo (segun el README del repositorio).
- Evaluacion y entrenamiento reproducibles con codigo publicado bajo licencia MIT.
- No soporta tool calling, agentes, generacion de texto, codigo, matematicas, vision general ni capacidades multilingues: es un modelo de teledeteccion especializado.

## Casos de uso

- Asimilacion de datos para modelos numericos de prediccion meteorologica: estimar el perfil vertical de hielo estasimetricamente a partir de una imagen SEVIRI, donde solo hay observacion pasiva.
- Investigacion de procesos convectivos: generar conjuntos de volumenes 3D plausibles para estudiar topes nubosos y estructura vertical en regiones sin radar/lidar.
- Validacion y downscaling de reanalisis: comparar la distribucion vertical de hielo generada con reanalisis o con modelos atmosfericos sobre escenas SEVIRI.
- Simulacion de observaciones activas: sintetizar cortinas omitidas a partir de la imagen pasiva para enriquecer datasets de radar/lidar.
- Estimacion de incertidumbre: la naturaleza probabilistica permite cuantificar la dispersion entre muestras para un mismo pixel, util para fusion de sensores.
- Docencia y demostracion cientifica: el visor 3D y el codigo permiten explorar la reconstruccion generativa sobre escenas concretas.
- Analisis de climatologia nubosa regional: aplicar inferencia sobre disco completo para caracterizar la distribucion vertical de hielo a escala continental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint pesa 249 MB y el codigo espera `device="cuda"`, por lo que cabe en cualquier GPU con VRAM suficiente para el pipeline de inferencia.
- GPU recomendadas: no disponibles; el repo pide PyTorch con CUDA. Una GPU consumer con CUDA es suficiente en principio por el tamano del checkpoint.
- Cabe en GPU consumer: si, siempre que la VRAM soporte el procesamiento de la imagen y del volumen (dato no cuantificado en la informacion disponible).
- Opciones de despliegue: inferencia mediante el repositorio oficial de GitHub (scripts `cloudweaver oracle` y API Python `load_model`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables de reconstruccion 3D de nubes.

## Limitaciones y advertencias

- Solo predice contenido de hielo de nubes; las nubes liquidas no estan modeladas.
- Entrenado sobre imagenes SEVIRI; otros sensores no han sido probados.
- La imagen no determina univocamente la estructura 3D: el autor recomienda usar varias muestras, no una sola, para juzgar la incertidumbre.
- Riesgo de alucinacion: al ser generativo, puede producir estructuras verticales plausibles pero no reales; debe interpretarse como distribucion condicional.
- Licencia MIT: permite uso comercial y modificacion con atribucion, sin restricciones adicionales conocidas.
- El modelo no fue entrenado ni evaluado en otros idiomas ni dominios; no aplica.
- El repo de Hugging Face lleva descargas 0 y likes 0: ecosistema aun incipiente; el mantenimiento depende del repositorio de GitHub externo.

## Enlaces

- Hugging Face: https://huggingface.co/NewtNewt/CloudWeaver
- Paper: https://arxiv.org/abs/2612.29328
- Code: https://github.com/PaulBorneP/CloudWeaver
- Project page: https://paulbornep.github.io/cloudweaver/
- 3D viewer: https://paulbornep.github.io/cloudweaver/viewer.html
- Data: https://source.coop/taco/3dclouds
