# OutlierTDK/outlier-upscale-models

## Resumen
Repositorio de pesos de superresolución de imágenes convertidos para su ejecución en navegador con TensorFlow.js, empleados por la herramienta Exomaly Upscale (conocida como Outlier Upscale Method hasta el 7 de octubre de 2026) en sus niveles de calidad "High quality" y "Keep detail". El repositorio, mantenido por OutlierTDK, no contiene un modelo entrenado nuevo, sino conversiones sin cambios de pesos de cuatro checkpoints públicos: RealESRGAN_x4plus, RealESRGAN_x4plus_anime_6B, 4xNomos2_otf_esrgan y 4xHFA2k, todos con factor de escalado ×4 sobre arquitecturas RRDBNet.

Se resuelve así un problema de despliegue: llevar modelos de restauración de imagen real (Real-ESRGAN y derivados) a un pipeline cliente-side sin servidor, mediante un formato binario propio de float16 little-endian sin cabecera. El tamaño del repositorio es de 0,1 GB y los ficheros oscilan entre 8,9 MB (variante anime de 6 bloques) y 33,4 MB (variantes de 23 bloques), lo que permite cargarlos en navegador incluso en hosts con límite de 25 MiB por fichero, dividiendo los pesos grandes en dos partes.

Es relevante ahora porque las técnicas RRDBNet de Real-ESRGAN siguen siendo referencia para upscaling 2K/4K en inferencia ligera y sin GPU dedicada. La conversión a TensorFlow.js demuestra un camino práctico para integrar superresolución de calidad en aplicaciones web puramente front-end.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RRDBNet (superresolución ×4) |
| Parametros totales | no disponible (tamaños de fichero: 33,4 MB variantes de 23 bloques; 8,9 MB variante anime de 6 bloques) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no disponible (almacenamiento en float16 little-endian) |
| Idiomas soportados | no disponible (modelo de imagen, sin texto) |
| Licencia | BSD 3-Clause (Real-ESRGAN) y CC BY 4.0 (4xNomos2_otf_esrgan, 4xHFA2k) |
| Formato de pesos | binario propio float16 little-endian sin cabecera; utilización vía TensorFlow.js |

## Arquitectura y entrenamiento
Las cuatro variantes emplean RRDBNet, una red de superresolución basada en bloques residuales densos con convoluciones sucesivas. Las variantes generales (realesrgan-x4plus, nomos2-otf-esrgan-x4, hfa2k-x4) usan 23 bloques, mientras que la variante específica de anime (realesrgan-x4plus-anime6b) usa 6 bloques, reduciendo el tamaño a 8,9 MB. Todas realizan un upscaling de factor ×4.

El procedimiento de conversión se realiza en tools/convert_models.py del repositorio de la herramienta web, partiendo de los checkpoints originales. Solo se modifica el formato: las convoluciones se almacenan en orden (conv_first, cada body.i.rdbN.convM, conv_body, conv_up1, conv_up2, conv_hr, conv_last), cada una con su filtro TensorFlow [kh, kw, in, out] seguido de su bias. Los pesos no se han reentrenado ni editado. No hay datos publicados de dataset de entrenamiento ni de esquema de alineación (por ejemplo RLHF) en la información disponible; cada checkpoint original tiene su propio origen documentado.

## Capacidades
- Superresolución de imagen con factor de escalado ×4 y reconstrucción orientada a ruido real (Real-ESRGAN).
- Mejora de detalle para fotografías, con niveles de calidad "High quality" y "Keep detail" en la aplicación Exomaly Upscale.
- Tratamiento especializado de ilustración/anime mediante la variante realesrgan-x4plus-anime6b.
- Variantes alternativas de restauración general (4xNomos2_otf_esrgan, 4xHFA2k) orientadas a contenido fotográfico.
- Ejecución en navegador con TensorFlow.js, sin GPU dedicada ni dependencias de servidor.
- No soporta texto, visión generativa, tool calling, agentes, razonamiento multi-step ni capacidades multilingües.

## Casos de uso
- Upscaling de imágenes para fotografía en web: el modelo permite escalar ×4 una imagen desde el navegador, permitiendo al usuario obtener resultados 2K/4K sin subir su contenido a un servidor.
- Restauración de capturas y material fotográfico antiguo: las variantes RRDBNet generales (realesrgan-x4plus, 4xHFA2k) reutilizan el entrenamiento de Real-ESRGAN para reconstruir detalle perdido en imágenes con degradación.
- Tratamiento de ilustración y anime: la variante de 6 bloques (8,9 MB) ofrece un modelo más ligero y de carga rápida en navegador, adecuado para clientes con conexiones lentas.
- Integración como CAPA front-end en aplicaciones de edición: el formato binario sin cabecera permite descargar los pesos desde un CDN, evidenciando un bajo coste de distribución gracias a los ficheros de 33,4 MB divididos en dos partes.
- Evaluación comparativa de superresolución en el cliente: el repositorio permite a desarrolladores investigar cuatro checkpoints distintos con la misma interfaz binaria, comparando Real-ESRGAN frente a variantes de la comunidad como HFA2K y Nomos2.
- Prototipado de herramientas de previsualización en alta definición: la ejecución local con TensorFlow.js reduce costes de inferencia en la nube y evita problemas de privacidad al no transmitir imágenes del usuario.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM: no disponible (los tamaños de fichero de 33,4 MB y 8,9 MB sugieren que el modelo puede ejecutarse en memoria de navegador, pero no se publican requisitos de VRAM concretos).
- GPU recomendadas: no disponible; el uso previsto es TensorFlow.js en navegador, por lo que no se recomienda hardware específico.
- GPU de consumo: utilizable en iGPU/dispositivo cliente; la variante anime de 6 bloques (8,9 MB) es la más ligera.
- Despliegue: TensorFlow.js en navegador; la información no describe despliegue con vLLM, llama.cpp, Ollama ni TGI, marcos no aplicables a un modelo de imagen en este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se han incluido en la información disponible modelos comparables completos. Los checkpoints de origen (RealESRGAN_x4plus, RealESRGAN_x4plus_anime_6B, 4xNomos2_otf_esrgan y 4xHFA2k) se citan con arquitectura RRDBNet ×4, pero se carece de sus licencias completas y tamaños de repositorio para una comparativa cuantitativa fiable.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; al no haberse publicado datos de entrenamiento ni evaluación, no se puede caracterizar sesgo.
- Riesgo de alucinación: los modelos de superresolución generan detalle sintético; al estar destinados a restauración, pueden reconstruir texturas inexistentes en la imagen original.
- Limitaciones de contexto o idioma: no aplica contexto textual; no procesan texto.
- Licencias: pesos de Real-ESRGAN bajo BSD 3-Clause; 4xNomos2_otf_esrgan y 4xHFA2k bajo CC BY 4.0, con obligación de atribución y mención de cambios al autor original (Philip Hofmann). Debe revisarse el enlace de avisos de terceros antes de uso comercial.
- Producción: pese a la licencia permisiva, la conversión es de autoría comunitaria (OutlierTDK); no se publican métricas de calidad ni pruebas de estrés, y el formato binario sin cabecera exige seguir el orden de tensores documentado para integraciones no oficiales.
- El repositorio no incluye código de inferencia: solo pesos y descripción del formato; cualquier uso requiere implementar o reutilizar el loader de Exomaly Upscale.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/OutlierTDK/outlier-upscale-models
- Notas de licencias de terceros: https://upscale.exomaly.com/THIRD_PARTY_NOTICES.md
- Checkpoint nomos2-otf-esrgan-x4: https://huggingface.co/Phips/4xNomos2_otf_esrgan
- Checkpoint HFA2k: https://huggingface.co/Phips/4xHFA2k
- Releases de Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN/releases
- Paper Real-ESRGAN (ICCV Workshops 2021): no se proporciona enlace directo; referencia: Xintao Wang, Liangbin Xie, Chao Dong, Ying Shan, Real-ESRGAN: Training Real-World Blind Super-Resolution with Pure Synthetic Data.
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
