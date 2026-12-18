# wgradkowski/film-dust

## Resumen

`film-dust` (pack `r8-rgb-syn`, v2) es un modelo de segmentacion de imagen en formato ONNX desarrollado por wgradkowski que detecta polvo, suciedad y pelos en negativos de pelicula escaneados, tanto monocromos como en color, trabajando unicamente sobre la muestra visible. Resuelve un problema clasico de la digitalizacion analogica: la deteccion tradicional mediante plano infrarrojo (ICE) no esta disponible en pelicula B/N de plata ni en escaneos de color sin esa opcion.

El modelo es una U-Net de 3 canales con profundidad 4 y anchura base 16, con una capa log-oponente integrada en el grafo que transforma RGB lineal en `[L, log R - log G, log B - log G]`. El resultado es un mapa de confianza por pixel en `[0, 1]` a resolucion completa, sin inpainting. El pack pesa 7.862.302 bytes y esta pensado para el CLI/biblioteca Rust `gradusnikov/film-dust` v0.2.0 y para RAWmakase.

Su relevancia actual radica en que ofrece deteccion de defectos sin plano IR con una tasa de falsos positivos ordenes de magnitud inferior a un baseline clasico de diferencia de gaussianas (7,2 frente a 889 falsos por megapixel en HP5), a costa de una recall mas moderada, y con un flujo de trabajo que exige confirmacion humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net de 3 canales, profundidad 4, anchura base 16, capa log-oponente en grafo, salida sigmoide |
| Parametros totales | no disponible (peso ONNX de 7.862.302 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; procesa mosaicos de 512 x 512 px con solape de 64 px) |
| Tipos de cuantizacion | no disponible (se distribuye un unico `model.onnx`, opset 17) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17), empaquetado como pack `rawmakase-film-dust-pack` v1 (`dust-model.json` + `model.onnx` + `SHA256SUMS`) |

## Arquitectura y entrenamiento

La red es una U-Net de 3 canales con profundidad 4 y anchura base 16. La entrada es `[N, 3, H, W]` float32 en RGB lineal (transmision de negativo, `scanner-rgb-transmission` v1; los monocromos se replican a `[I, I, I]`). Antes de la red, una capa integrada transforma RGB lineal a `[L, log R - log G, log B - log G]`, de modo que el polvo opaco aparece como un desplazamiento en `L` con croma local plano y la mascara naranja de un negativo de color se convierte en un desplazamiento de croma constante. La salida es `[N, 1, H, W]` float32 con probabilidad de defecto por pixel en `[0, 1]`. La inferencia se hace por mosaicos de 512 x 512 px con solape de 64 px, bordes reflejados y mezcla con rampa lineal.

El entrenamiento se realizo exclusivamente con pares sinteticos, sin escaneos reales con su polvo real. El modelo se inicializo desde `r4-mixed` (canal de log-luma copiado, croma a cero) y se entrenaron 3.500 pasos (`best.pt`) con 4 x 2.000 pares sinteticos balanceados de monocromo y color, a escalas de escaner y de camara, con aumentos `channel_exposure`, `chroma_dropout` y `channel_permute`. El 70 % de las formas de defecto procede de FILM-AA (Ivanova, Williamson y Henderson, Eurographics 2023, doi:10.1111/cgf.14749).

El punto de operacion por defecto aplica confianza >= 0,5, componentes conexos de 8 vecinos y conserva un componente solo si su pixel mas oscuro queda al menos 4,0 desviaciones locales de grano por debajo de su mediana de fondo en 15 x 15 (`min_contrast = 4.0`, sobre intensidad de escaner de 1 canal).

## Capacidades

- Deteccion de polvo, suciedad y pelos en negativos de pelicula monocromos y en color a partir de la muestra visible, sin plano infrarrojo.
- Segmentacion densa por pixel: genera un mapa de confianza a resolucion completa en `[0, 1]`.
- Procesamiento por mosaicos con solape y mezcla, lo que permite aplicarlo a escaneos de alta resolucion.
- Inferencia en CPU con ONNX Runtime 1.23.2; no requiere GPU.
- Integracion como CLI o biblioteca Rust (`film-dust`) y en RAWmakase.
- Paridad numerica verificada: inferencia por mosaicos bit-identica entre `film-dust` y la salida nativa de ONNX Runtime en RAWmakase, y coincidencia con PyTorch dentro de 2,97 x 10^-5 de diferencia absoluta maxima con 0 cambios de umbral.
- No realiza inpainting ni reparacion: solo sugiere detecciones para previsualizar y confirmar.
- No dispone de tool calling, razonamiento multi-paso ni capacidades multilingues o de audio.

## Casos de uso

- Digitalizacion de archivo fotografico en B/N: escanear negativos de plata con SilverFast u otro escaner sin ICE y usar el modelo para localizar polvo y pelos antes de la limpieza manual, aprovechando que funciona sin plano infrarrojo.
- Flujo RAWmakase: integrar el pack en el pipeline de revelado de negativos para generar una capa de sugerencias de defectos sobre la imagen lineal 16 bits y permitir al usuario excluir reparaciones.
- Previsualizacion interactiva en escritorio: el CLI `film-dust predict` produce mapas de confianza a resolucion completa en CPU, adecuado para un flujo de revision humana donde el fotografo confirma cada componente detectado.
- Control de calidad por lotes: procesar rollos completos y contar componentes detectados por megapixel para decidir que fotogramas requieren limpieza manual o reescaneo, usando el umbral de contraste 4,0 como filtro de grano.
- Limpieza de negativos de color sin ICE: aplicar el modelo a escaneos de camara de negativos en color (validado de forma preliminar en Kodak Gold 200) para detectar defectos que el escaner no marca por infrarrojos.
- Herramientas de restauracion de imagen en Rust: reutilizar la biblioteca `film-dust` como componente de segmentacion dentro de una aplicacion mayor de restauracion, con ONNX Runtime como unica dependencia de inferencia.
- Investigacion en sintesis de defectos: emplear el modelo y el esquema de datos sinteticos con formas de FILM-AA como referencia para entrenar o evaluar detectores de defectos en pelicula.

## Benchmarks y rendimiento

Metricas sobre escaneos reales privados anotados por humanos (228 regiones de validacion en 71 fotogramas Ilford HP5 Plus escaneados con SilverFast y 43 fotogramas de negativo digitalizados con camara; 254 componentes de defecto puntuados; 140 regiones de ojos pintadas):

| Modelo | Recall HP5 | Falsos HP5 / MP | Recall camara | Falsos camara / MP | Ojos (/140) |
|---|---|---|---|---|---|
| v2 (`r8-rgb-syn`, 3 canales, contraste >= 4) | 0,672 | 7,2 | 0,782 | 20,7 | 11 (873 px) |
| `r8-rgb-syn`, sin filtro | 0,721 | 10,7 | 0,798 | 27,2 | 16 (1.039 px) |
| v1 (`r4-mixed`, 1 canal, contraste >= 4) | 0,672 | 9,6 | 0,782 | 22,9 | 11 (904 px) |
| `r4-mixed`, sin filtro | 0,738 | 16,2 | 0,803 | 29,5 | 16 (1.166 px) |
| Baseline diferencia de gaussianas | 0,885 | 889 | 0,446 | 894 | no disponible |

Comprobacion exploratoria en color (11 fotogramas Kodak Gold 200 etiquetados por IR, retenidos en zero-shot, 178,15 MP, 48 defectos, mismo rollo; preliminar, no generaliza a multiple stock):

| Modelo (contraste >= 4) | Recall de componentes | Componentes falsos / MP | FP px / MP |
|---|---|---|---|
| v2 (`r8-rgb-syn`, 3 canales) | 0,958 (46/48) | 84,6 | 2.749,7 |
| v1 (`r4-mixed`, 1 canal) | 0,958 (46/48) | 95,2 | 3.161,4 |

Paridad: inferencia por mosaicos bit-identica en los 5 casos de paridad (`512²`, `533 x 777`, `37 x 100`, `100 x 137` mono y un recorte real de Kodak Gold de `901 x 1203`) entre `film-dust` y RAWmakase, y coincidencia con PyTorch dentro de 2,97 x 10^-5 de diferencia absoluta maxima con 0 cambios de umbral.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo se ha probado en CPU con ONNX Runtime 1.23.2 y un peso de 7.862.302 bytes.
- GPU recomendadas: no disponible (no se documenta uso de GPU).
- GPU de consumo: no aplica; el despliegue previsto es en CPU.
- Despliegue: ONNX Runtime 1.23.2 (CPU), CLI/biblioteca Rust `gradusnikov/film-dust` v0.2.0 y RAWmakase. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto / entrada | Rendimiento | Licencia |
|---|---|---|---|---|---|
| `film-dust` v2 (`r8-rgb-syn`) | U-Net 3 canales sobre RGB lineal, sin IR | no disponible (ONNX de 7,86 MB) | Mosaicos de 512 x 512 px | Recall 0,672 / 7,2 falsos por MP en HP5; 0,782 / 20,7 en camara | MIT |
| `film-dust` v1 (`r4-mixed`) | U-Net 1 canal sobre intensidad de escaner | no disponible | Mosaicos de 512 x 512 px | Recall 0,672 / 9,6 falsos por MP en HP5; 0,782 / 22,9 en camara | MIT |
| Baseline diferencia de gaussianas | Filtro clasico de deteccion de motas | no aplica | Imagen completa | Recall 0,885 / 889 falsos por MP en HP5; 0,446 / 894 en camara | no aplica |

No se dispone de datos de otros modelos de deteccion de polvo en pelicula en la informacion proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente con humano en el bucle: siguen apareciendo falsos positivos pequenos (grumos de grano, reflejos especulares, huecos de cielo entre follaje a contraluz); hay que previsualizar y permitir excluir reparaciones.
- Requiere transmision lineal de negativo: la entrada debe ser un escaneo de negativo en transmision lineal de 16 bits a resolucion completa, sin codificacion gamma, perfil ICC, niveles automaticos ni inversion.
- Cobertura de color preliminar: la validacion real en color se limita a un solo rollo Kodak Gold 200, por lo que no se puede afirmar generalizacion a multiples emulsiones.
- Entrenamiento con una sola semilla y exclusivamente con datos sinteticos: no se ha entrenado con ningun escaneo real con su polvo real.
- No realiza inpainting: las detecciones son sugerencias, no reparaciones automaticas silenciosas.
- Dependencia de atribucion: el 70 % de las formas de defecto proviene de FILM-AA, con consideraciones de licencia detalladas en `THIRD_PARTY_LICENSES.md`.
- Licencia MIT: permite uso comercial, pero debe conservarse el aviso de copyright y las atribuciones de terceros.
- No hay datos de sesgos, idiomas ni contexto porque el modelo no opera sobre texto.

## Enlaces

- Hugging Face: https://huggingface.co/wgradkowski/film-dust
- Repositorio CLI/biblioteca Rust: https://github.com/gradusnikov/film-dust
- RAWmakase: https://github.com/pch/rawmakase
- Release v0.1.0 con el pack v1 `r4-mixed`: https://github.com/gradusnikov/film-dust/releases/tag/v0.1.0
- Paper FILM-AA (Ivanova, Williamson y Henderson, Eurographics 2023): https://doi.org/10.1111/cgf.14749
