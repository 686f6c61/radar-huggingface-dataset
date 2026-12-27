# Siro0202/fast-sam-3d-body-p150a

## Resumen

Fast SAM 3D Body p150a es un port a TTNN (la pila de software de Tenstorrent para su acelerador Blackhole p150a) del modelo Fast SAM 3D Body, que recupera un malla corporal 3D completa y los parametros SMPL a partir de una unica imagen RGB. El modelo original es obra de Meta (facebook/sam-3d-body-dinov3) y este port lo adapta a hardware Tenstorrent manteniendo los pesos originales. Su proposito es reducir la inferencia de recuperacion de cuerpo humano en 3D a un tiempo de 63,2 ms por fotograma en una sola tarjeta p150a, comparable a los ~65 ms reportados por los autores del modelo sobre una RTX 5090.

La relevancia de esta ficha radica en que es una de las primeras materializaciones de un pipeline de vision 3D complejo (detector, modelo de profundidad MoGe-2, codificador, dos decodificadores y modelo corporal SMPL) ejecutado de extremo a extremo sobre un acelerador no-GPU, con cuantizacion y optimizaciones especificas de la arquitectura de tiles de Tenstorrent. El paquete incluye configuraciones alternativas que intercambian precision por latencia (MPJPE de 2,96 mm a 4,32 mm segun la configuracion) y un modo de video con 396 fotogramas procesados en 60,3 ms de media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (backbone DINOv3 segun el modelo base facebook/sam-3d-body-dinov3; el port usa operaciones TTNN) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision image-to-3D; las entradas son imagenes RGB) |
| Tipos de cuantizacion | BF16 (se indica explicitamente que los pesos son BF16 en lugar de BFP8); no se declaran otros esquemas |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | sam-license (licencia de SAM 3D Body, enlazada en el README) |
| Formato de pesos | No disponible de forma explicita; el paquete se distribuye como bundle con script setup_p150a.sh y pesos publicos con checksums |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Fast SAM 3D Body, basado en facebook/sam-3d-body-dinov3, un modelo de recuperacion de malla humana que combina un codificador DINOv3 con decodificadores de cuerpo y manos y un modelo de profundidad MoGe-2. La salida es una malla de 18.439 vertices, 70 keypoints 3D y parametros SMPL (76 valores: orientacion 3, pose 63, forma 10), mas la traslacion de camara.

El port introduce numerosas optimizaciones de bajo nivel sobre TTNN: comparticion de tiles para matrices de articulacion y skinning, consolidacion de operaciones (atenacion sin mascara densa, productos matriciales con bias, residual y SwiGLU en una sola pasada), fusion de la cinematica directa y actualizacion de predicciones de ambos decodificadores (de unas 370, 830 y 1.750 operaciones a llamadas C++ unicas), y recorte de los tres cultivos en una unica operacion. Incluye aproximaciones que alteran el resultado pero se mantienen dentro de tolerancias: convoluciones de MoGe-2 que parten de 6x6 en lugar de 35x35, fusion de parches por grupos de cuatro en los bordes de los cultivos de manos a partir del bloque 8 de 32, y fusion de parches del cultivo corporal a partir del bloque 12. No se documenta un proceso de entrenamiento o re-entrenamiento especifico para el port; se reutilizan los pesos originales.

## Capacidades

- Generacion de malla 3D de cuerpo completo a partir de una imagen RGB (18.439 vertices).
- Prediccion de parametros SMPL (orientacion, pose y forma) y 70 keypoints 3D.
- Estimacion de profundidad y traslacion de camara (via MoGe-2).
- Deteccion y segmentacion de personas en la escena (el propio modelo indica cuantas personas encuentra).
- Procesamiento de video: el script run_p150a.py acepta carpetas de fotogramas o clips MP4.
- Inferencia por fotograma individual con 60,3-63,2 ms de latencia en p150a.
- Soporte de configuraciones alternativas (q-base, u65-ht35-seq2, u65-ht35-seq2-moge-compact) para ajustar precision frente a latencia.
- No se declaran capacidades de texto, tool calling, razonamientoAgentico ni multilingues.

## Casos de uso

- Captura de movimiento sin sensores en estudios de animacion: cada fotograma de un video de un actor se convierte en parametros SMPL y una malla 3D con 60 ms de latencia, lo que permite procesar en tiempo casi real un clip de 381 fotogramas como el que el autor reporta.
- Reconstruccion 3D para e-commerce y moda virtual: a partir de una foto de un modelo se obtiene una malla de 18.439 vertices util para probadores virtuales; la precision de 2,5-3,1 mm de PVE en la configuracion recomendada es adecuada para prendas y ajustes de talla.
- Telepresencia y avatares en tiempo real: el pipeline completo (detector + profundidad + codificadores + decodificadores + SMPL) puede ejecutarse en una sola p150a a razon de ~16 fotogramas por segundo, lo que permite reconstruir al usuario para un avatar digitalizado.
- Analisis biomecanico y deportivo: la salida de 70 keypoints y parametros de pose SMPL posibilita estudiar posturas y trayectorias articulares sin marcadores, con la ventaja de que la inferencia cabe en un acelerador de bajo consumo.
- Investigacion en vision por computador sobre aceleradores no-GPU: el paquete incluye comparativas numericas contra la implementacion de referencia FP32 en CPU, lo que lo hace util para validar portabilidades y medir tolerancias de aproximacion.
- Sistemas de vigilancia y conteo de personas: el campo "people" de la salida indica cuantas personas detecta el modelo en cada fotograma; util en escenarios de un solo sujeto donde solo se confian filas con 1.
- Prototipado rapido de pipelines image-to-3D: al distribuirse como bundle con scripts de instalacion y checksums, permite reproducir resultados en entornos Linux con Python 3.12 y ~5 GB de disco.

## Benchmarks y rendimiento

| Configuracion | ms por fotograma | MPJPE | PVE | PVE en foto reservada |
|---|---:|---:|---:|---:|
| q-base (primer port TTNN) | 278,1 | 2,96 mm | 1,99 mm | 1,59 mm |
| u65-ht35-seq2 | 64,5 | 3,88 mm | 2,74 mm | 2,74 mm |
| u65-ht35-seq2-moge-compact (recomendada) | 63,2 | 4,32 mm | 3,14 mm | 2,53 mm |
| Fast SAM 3D Body en RTX 5090 (autores) | ~65 | — | — | — |

Resultados en video (clip de 396 fotogramas a 1280x720, comparados sobre 381 fotogramas con una persona detectada):

| Configuracion | ms media / p95 | Error de longitud focal | Keypoints de cuerpo | Keypoints totales (media / mediana) |
|---|---:|---:|---:|---:|
| q-base | 262,3 / 273,6 | referencia | referencia | referencia |
| u65-ht35-seq2 | 61,7 / 62,0 | 17,5% | 7,4 mm | 11,7 / 7,4 mm |
| u65-ht35-seq2-moge-compact | 60,3 / 60,6 | 1,5% | 2,7 mm | 8,8 / 3,2 mm |

Las mediciones de tiempo son de batch 1 y una persona, incluyendo detector, modelo de profundidad, codificador, ambos decodificadores y modelo corporal; la decodificacion del fotograma no se incluye. Se reporta 60,8 ms para una foto de 480x640 y 65,6 ms para 2250x1500. Los errores se miden como el peor de tres fotos frente al codigo de los autores en FP32 sobre CPU, sin alineacion. La cifra de RTX 5090 proviene del articulo de los autores y no fue medida por el port.

## Requisitos de hardware

- Acelerador Tenstorrent Blackhole p150a con controlador y firmware compatibles con ttnn 0.82.0.
- Sistema operativo Linux y Python 3.12; unos 5 GB de disco.
- Los pesos de SAM 3D Body son de acceso restringido (gated) y requieren solicitud previa en facebook/sam-3d-body-dinov3.
- No se indican requisitos de VRAM ni compatibilidad con GPU de consumo: el modelo esta disenado para ejecutarse en p150a, no se ofrece ruta de despliegue en vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 63,2 ms por fotograma en la configuracion recomendada (60,8-65,6 ms segun resolucion); en video, 60,3 ms de media y 60,6 ms en p95.
- Es necesario que los dos primeros fotogramas muestren exactamente una persona para calentar el grafo antes del trazado; el trazado tarda unos 30 segundos tras compilar los kernels.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tipo | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fast SAM 3D Body p150a (este port) | No disponible | Vision image-to-3D | 63,2 ms; MPJPE 4,32 mm | sam-license | Bundle para p150a |
| facebook/sam-3d-body-dinov3 | No disponible | Vision image-to-3D | No disponible | sam-license | Hugging Face (gated) |
| Fast SAM 3D Body (autores del paper) | No disponible | Vision image-to-3D | ~65 ms en RTX 5090 | sam-license | No disponible en esta ficha |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros modelos de recuperacion de malla humana 3D (como SMPLify, HMR, PIFu o similares) en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El propio README advierte que el bundle no ha sido ejecutado aun en una tarjeta p150a: todas las cifras provienen del arbol de desarrollo del autor, y la parte de run_p150a.py que abre y cierra la tarjeta no esta probada.
- Los pesos de SAM 3D Body estan restringidos y hay que solicitar acceso antes de descargar; el uso comercial queda sujeto a la licencia sam-license.
- Las optimizaciones introducen aproximaciones (convoluciones de MoGe-2 que parten de 6x6, fusion de parches por grupos de cuatro en bloques avanzados) que cambian el resultado de forma medible: los errores de MPJPE y PVE citados las incluyen.
- La configuracion recomendada tiene mayor error de keypoints que q-base (4,32 mm frente a 2,96 mm) a cambio de reducir la latencia de 278,1 ms a 63,2 ms.
- En video, el error de longitud focal de la configuracion recomendada es del 1,5%, pero la configuracion alternativa u65-ht35-seq2 alcanza el 17,5%, lo que desplaza todo el cuerpo.
- Se observa un artefacto conocido: una mano oculta que salta en fotogramas aislados.
- El detector puede no encontrar personas en una escena (el README indica que las filas solo son confiables cuando "people" es 1); no esta pensado para varias personas.
- El calentamiento del grafo exige que los dos primeros fotogramas muestren exactamente una persona; el trazado tarda alrededor de 30 segundos.
- El tiempo reportado no incluye la decodificacion de la imagen.
- El repo tiene 0 descargas y 0 likes, y un tamano de 0,0 GB, lo que sugiere que los pesos no se distribuyen en el repo sino que se descargan aparte.

## Enlaces

- Hugging Face: https://huggingface.co/Siro0202/fast-sam-3d-body-p150a
- Modelo base: https://huggingface.co/facebook/sam-3d-body-dinov3
- Licencia SAM 3D Body: https://github.com/facebookresearch/sam-3d-body/blob/main/LICENSE
- Paper Fast SAM 3D Body: https://arxiv.org/abs/2603.15603
- Referencias adicionales citadas en tags: https://arxiv.org/abs/2612.24195, https://arxiv.org/abs/2602.15989, https://arxiv.org/abs/2507.02546, https://arxiv.org/abs/2508.10104
