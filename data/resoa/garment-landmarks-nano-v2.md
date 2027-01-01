# resoa/garment-landmarks-nano-v2

## Resumen

`resoa/garment-landmarks-nano-v2` es un modelo de deteccion de puntos clave (landmarks) para prendas de vestir, desarrollado por el usuario `resoa` y publicado en Hugging Face con licencia MIT. Su proposito es localizar 10 coordenadas (x, y) sobre la silueta de una prenda —una tarea de vision por computador orientada al control de calidad en la industria textil y a la generacion automatica de fichas tecnicas (techpacks)—. La version v2 sustituye el backbone de v1 (128 px) por una arquitectura residual multi-escala que pasa de 192x192 a 24x24 con una cabeza de soft-argmax, alcanzando 0,935 MB en formato ONNX y 2,90 ms por recorte en CPU.

El modelo es relevante por su relacion precision/tamano: con menos de 1 MB de pesos supera a su predecesor en el benchmark Fashionpedia `val2020` (NME 0,0530 frente a 0,0714; PCK@0.05 del 74,77 % frente al 54,73 %) y anade un sobremuestreo 3x de ejemplos dificiles (vestidos, minifaldas y prendas sin mangas, con tirantes o strapless), cuyos resultados se miden de forma separada (NME 0,0475, PCK@0.05 = 76,8 % en 770 muestras). Su ejecucion en CPU a 2,90 ms por recorte lo hace apto para inspeccion en linea o preprocesado masivo sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red residual multi-escala (192x192 → 24x24) con cabeza de soft-argmax |
| Parametros totales | no disponible (pesos ONNX de 0,935 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 192x192) |
| Tipos de cuantizacion | no disponible (distribucion en ONNX; el autor no detalla precision, FP32 por defecto en ONNX) |
| Idiomas soportados | no aplica (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (entradas `rgb_192`, salida `landmarks_10x2`) |

## Arquitectura y entrenamiento

La model card describe un backbone residual multi-escala que procesa recortes de 192x192 pixeles y reduce la resolucion hasta 24x24, rematado por una cabeza de soft-argmax que produce de forma diferenciable las 10 coordenadas (x, y) de los puntos clave de la prenda. La salida documentada es un tensor `landmarks_10x2`, y la paridad numerica entre la implementacion PyTorch y la exportacion ONNX se cifra en 3,58e-07, lo que indica una exportacion fiel sin perdida apreciable de precision.

El entrenamiento se apoyo en el conjunto de datos Fashionpedia y se evaluo sobre una particion `val2020` de 1.976 prendas estrictamente disjunta a nivel de imagen respecto al entrenamiento. La principal innovacion respecto a v1 es el sobremuestreo 3x de ejemplos dificiles (vestidos, minifaldas, prendas sin mangas, strapless y con tirantes finos), lo que explica la mejora sustancial en el subconjunto de vestidos y prendas sin mangas. No hay informacion disponible sobre el numero de tokens, composicion detallada del dataset, funciones de perdida ni fases de ajuste fino o RLHF; al ser un modelo de vision, no aplica RLHF.

## Capacidades

- Deteccion de 10 puntos clave (x, y) por prenda sobre recortes de imagen RGB de 192x192.
- Inferencia multi-escala (192x192 → 24x24) mediante backbone residual y soft-argmax.
- Ejecucion en CPU a 2,90 ms por recorte, apta para procesado de alto volumen sin acelerador.
- Exportacion a ONNX con paridad verificada frente a PyTorch (3,58e-07 de diferencia maxima).
- Rendimiento reforzado en prendas dificiles: vestidos, minifaldas, prendas sin mangas, strapless y con tirantes.
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo de vision por computador sin componente de lenguaje).
- No dispone de vision generativa: solo regresion de landmarks, no descripcion de imagenes ni generacion.

## Casos de uso

- Control de calidad en linea de produccion textil: cada prenda fotografiada se recorta y se pasa por el modelo ONNX en CPU (2,90 ms por recorte) para verificar que las costuras, el escote, los hombros y el bajo caen donde dicta el patron; los 10 landmarks permiten medir desviaciones geometricas y rechazar unidades fuera de tolerancia.
- Generacion automatica de techpacks: a partir de una foto frontal de la prenda, los 10 puntos clave se proyectan sobre la plantilla de ficha tecnica para anotar escote, hombros, sisa, cintura y bajo sin intervencion manual.
- Normalizacion de catalogos de e-commerce: los landmarks permiten reencuadrar, alinear y redimensionar automaticamente las fotos de producto a un encuadre canonico, mejorando la consistencia visual entre referencias y reduciendo trabajo de retoque.
- Etiquetado y anotacion asistida de datasets de moda: el modelo preetiqueta los puntos clave sobre grandes volumenes de imagenes de prendas y un revisor humano solo corrige casos dudosos, acelerando la creacion de nuevos datasets de moda.
- Recomendacion de tallaje y ajuste virtual: midiendo distancias relativas entre landmarks (hombro-hombro, cintura-bajo) y conociendo la escala de la foto se estiman proporciones de la prenda utiles para sugerir talla o comparar con medidas antropometricas.
- Analisis de surtido y tendencias: procesando catalogos historicos con el modelo en ONNX se extraen siluetas y proporciones (largo de manga, caida de escote, longitud de falda) para agrupar prendas por tipologia y detectar cambios de tendencia a escala.
- Verificacion de conformidad en aprobaciones de muestras: en el flujo entre proveedor y marca, la comparacion de los 10 landmarks entre la muestra fisica fotografiada y la referencia del techpack detecta desplazamientos de costuras antes de aprobar la produccion en serie.

## Benchmarks y rendimiento

Los resultados proporcionados por el autor sobre el benchmark Fashionpedia `val2020` (1.976 prendas, particion estrictamente disjunta a nivel de imagen) son los siguientes:

| Modelo | NME global ↓ | PCK@0.05 global ↑ | PCK@0.10 global ↑ | NME subconjunto vestidos y sin mangas ↓ |
|---|---:|---:|---:|---:|
| Baseline de plantilla media | 0,0967 | 27,73 % | 65,49 % | — |
| `resoa/garment-landmarks-nano` (v1, 128 px) | 0,0714 | 54,73 % | 81,61 % | — |
| `resoa/garment-landmarks-nano-v2` (192 px) | **0,0530** | **74,77 %** | **87,16 %** | **0,0475** (PCK@0.05 = 76,8 %, n = 770) |

La v2 reduce el NME un 25,8 % respecto a v1 (de 0,0714 a 0,0530) y mejora el PCK@0.05 en 20,04 puntos porcentuales (de 54,73 % a 74,77 %). En el subconjunto especifico de vestidos y prendas sin mangas (770 muestras) obtiene NME 0,0475 y PCK@0.05 del 76,8 %. La paridad PyTorch-ONNX medida es de 3,58e-07.

## Requisitos de hardware

- VRAM estimada: practicamente nula; con un ONNX de 0,935 MB el modelo cabe en cualquier dispositivo y opera en CPU a 2,90 ms por recorte.
- GPU recomendadas: no se requiere GPU; cualquier GPU consumer (RTX 3050, RTX 4090) o incluso iGPU puede ejecutarlo, pero la ganancia marginal frente a CPU sera limitada por el bajo coste por inferencia.
- Cabe en GPU consumer: si, en todas; el modelo no exige VRAM especifica.
- Opciones de despliegue: ONNX Runtime (CPU o GPU) como opcion principal, dado que el artefacto publicado es ONNX; despliegue via servidor HTTP con ONNX Runtime Server o integracion en pipelines de Python con `onnxruntime`. No hay informacion disponible sobre soporte directo en vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje y no aplican a este artefacto de vision.
- Latencia y throughput: 2,90 ms por recorte en CPU segun el autor, lo que equivale a unos 345 recortes por segundo en un solo nucleo; el throughput real depende del numero de hilos y del hardware.

## Comparativa con modelos similares

No hay informacion disponible sobre modelos comparables de deteccion de landmarks de prendas en la informacion proporcionada. La unica referencia directa es la version anterior del mismo autor, con la que se compara en la tabla siguiente:

| Modelo | Parametros / tamano | Entrada | NME global ↓ | PCK@0.05 global ↑ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `resoa/garment-landmarks-nano-v2` | 0,935 MB ONNX | 192x192 | 0,0530 | 74,77 % | MIT | Hugging Face |
| `resoa/garment-landmarks-nano` (v1) | no disponible | 128x128 | 0,0714 | 54,73 % | MIT (heredada) | Hugging Face |
| Baseline de plantilla media | no aplica | no aplica | 0,0967 | 27,73 % | no aplica | no aplica |

## Limitaciones y advertencias

- Sesgos: el entrenamiento se basa en Fashionpedia, cuyas imagenes provienen de un catalogo de moda concreto; el rendimiento puede degradarse con prendas de otras regiones, estilos etnicos, ropa infantil o uniformes no representados.
- Alucinacion: al ser un modelo de regresion de coordenadas, no "alucina" texto, pero puede predecir landmarks plausibles aunque la prenda este ocluida, mal recortada o no sea una prenda valida; conviene acompanar la salida con una score de confianza o una comprobacion de coherencia geometrica.
- Contexto y recorte: la resolucion de entrada es 192x192, de modo que prendas muy grandes o fotografias sin recorte previo que incluyan cuerpo, fondo o varias prendas pueden degradar la precision; el preprocesado de recorte es responsabilidad del usuario.
- Dependencia de idioma: no aplica; el modelo no procesa texto.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con la unica condicion de conservar el aviso de copyright; no obstante, el licenciamiento de los datos de entrenamiento (Fashionpedia) debe verificarse por separado antes de uso comercial a gran escala.
- Caveats de produccion: el repositorio indica 0 descargas y 0 likes, y el estado de la model card no detalla datos de entrenamiento ni protocolo de evaluacion mas alla de Fashionpedia `val2020`; se recomienda una validacion propia sobre el catalogo objetivo antes de desplegar. El tamano del repo figura como 0,0 GB, por lo que conviene comprobar la integridad de los ficheros descargados.
- No se documentan comportamientos del modelo ante imagenes no relacionadas con prendas, ni umbrales recomendados para descartar inferencias de baja confianza.

## Enlaces

- Hugging Face: https://huggingface.co/resoa/garment-landmarks-nano-v2
- Modelo v1 (referencia): https://huggingface.co/resoa/garment-landmarks-nano
