# StarpowerTechnology/WVY-Lilac

## Resumen

WVY-Lilac es un transformer de 3,7 millones de parametros entrenado desde cero por StarpowerTechnology para generar codigo three.js. Su proposito es muy concreto: dado el inicio de un fichero hasta el titulo, completa entre 52.000 y 54.000 caracteres de codigo que reproducen escenas de lilas en terracota, en ocho variantes (cuatro colores y dos estilos, natural y de lana).

El modelo no aprende three.js de forma general, sino que memoriza deliberadamente ocho ficheros HTML minificados. Con decodificacion greedy, las ocho salidas son identicas byte a byte a los ficheros de entrenamiento, tanto en PyTorch como en el port JavaScript incluido. Es un ejemplo de juguete de entrenamiento desde cero en CPU (unas 1,5 horas en 2 nucleos) con cuantizacion int8 de 3,7 MB, orientado a demostrar el pipeline completo: tokenizador, entrenamiento, exportacion y inferencia en navegador.

Su relevancia es mas didactica que de produccion: sirve como referencia reproducible de un tiny-GPT con ventana deslizante, etiquetas de version y exportacion int8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 4 capas, ancho 256, 8 cabezas, RoPE, ventana deslizante de 128 tokens, embeddings de entrada y salida atados |
| Parametros totales | 3,7 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (ventana deslizante) |
| Tipos de cuantizacion | int8 con una escala float32 por fila (layer norms y tabla de etiquetas en float32) |
| Idiomas soportados | no disponible (tokenizador byte-level BPE de 2.048 tokens, ~2,8 caracteres por token) |
| Licencia | no disponible |
| Formato de pesos | `lilac-int8.bin` (int8, 3,7 MB), configuracion y tabla de tokens en `lilac.json`, inferencia en `lilac.js` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 4 capas y anchura 256 con 8 cabezas de atencion, embeddings posicionales rotatorios (RoPE), ventana deslizante de 128 tokens y pesos de embedding atados entre entrada y salida. El tokenizador es un byte-level BPE de 2.048 tokens (unos 2,8 caracteres por token), reconstruible con `tok.py` a partir de `data/`, y la tabla de tokens viaja en `lilac.json`. A cada posicion se le suma una etiqueta de version aprendida (`any` mas las ocho etiquetas de escena), de modo que el modelo sabe en todo momento que fichero esta escribiendo.

El entrenamiento se realizo en 2 nucleos de CPU durante aproximadamente 1,5 horas, con AdamW y tasa de aprendizaje coseno, en lotes de 48 x 128 tokens y sin perdida en las primeras 24 posiciones de cada ventana. Consta de tres fases: 1.500 pasos de preentrenamiento sobre ventanas aleatorias de 128 tokens de los ocho ficheros con la etiqueta `any`; 2.500 pasos de ajuste fino con la etiqueta real de cada fichero; y pasadas dirigidas que sobremuestrean los 50 a 58 tokens dependientes de la version de cada fichero, el final de cada fichero y las dos posiciones debiles detectadas por `scan.py` con contexto completo de 128 tokens.

## Capacidades

- Generacion de codigo three.js: completa ficheros HTML minificados de 52.000 a 54.000 caracteres a partir del inicio hasta el titulo.
- Ocho variantes de escena: `pink_natural`, `purple_natural`, `violet_natural`, `white_natural` (lila realista en maceta de terracota, con viento e iluminacion desde la izquierda) y `pink_yarn`, `purple_yarn`, `violet_yarn`, `white_yarn` (la misma lila tejida de lana, con petalos en bucle, capullos enrollados, hojas cosidas, tallos trenzados y maceta de punto).
- Reproduccion exacta: con decodificacion greedy, las ocho salidas son identicas byte a byte a los ficheros de entrenamiento, tanto en PyTorch como en el port JavaScript `lilac.js`.
- Inferencia en navegador: `lilac.js` es una implementacion sin dependencias usada por el Space oficial.
- Seleccion de version mediante etiqueta aprendida (`any` mas las ocho etiquetas), inyectada en cada posicion.
- No dispone de tool calling, function calling, soporte de agentes, razonamiento multi-paso, capacidades multilingues ni vision.

## Casos de uso

- Demostracion educativa de entrenamiento desde cero: el repositorio incluye `model.py`, `train.py`, `tok.py`, `scan.py` y `export.py`, lo que permite reproducir el pipeline completo en pocas horas de CPU y estudiar cada etapa.
- Inferencia en navegador sin servidor: `lilac.js` y el Space oficial permiten ejecutar el modelo en el cliente con los pesos int8 de 3,7 MB, util para articulos y talleres sobre despliegue en JavaScript.
- Estudio de memorizacion y cuantizacion: al comparar las salidas greedy con los ficheros originales se puede verificar que la cuantizacion int8 por fila con escalas float32 no degrada la reproduccion exacta.
- Generacion de escenas three.js de referencia: los ocho ficheros HTML minificados sirven como plantillas de escenas de lilas en terracota o de lana para experimentos de renderizado web.
- Banco de pruebas de ventana deslizante: la ventana de 128 tokens y el analisis de posiciones debiles con `scan.py` permiten estudiar el efecto del contexto en la prediccion de tokens dependientes de la version.
- Prueba de exportacion a int8: `export.py` y `lilac-int8.bin` sirven como caso de referencia para validar un formato de pesos cuantizado con escalas por fila y capas en float32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es que, con decodificacion greedy, las ocho salidas son identicas byte a byte a los ficheros de entrenamiento en PyTorch y en `lilac.js`.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB con los pesos int8 de 3,7 MB; el modelo cabe en cualquier GPU consumer y tambien en CPU.
- GPU recomendadas: no se requiere GPU; el entrenamiento se realizo en 2 nucleos de CPU en unas 1,5 horas.
- Cabe en GPU consumer: si, en cualquier modelo, y tambien en navegador mediante `lilac.js`.
- Opciones de despliegue: `generate.py` (PyTorch), `lilac.js` (JavaScript sin dependencias) y el Space oficial en Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WVY-Lilac | 3,7 M | 128 tokens | Reproduccion exacta de 8 ficheros | no disponible | Hugging Face y Space |
| TinyStories (referencia de tiny-GPT) | 1-33 M | 512-2.048 tokens | Generacion de texto narrativo | MIT (segun variante) | Hugging Face |
| Modelos de generacion de codigo three.js | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables de la misma tarea en la informacion proporcionada.

## Limitaciones y advertencias

- Memorizacion deliberada: el modelo reproduce los ocho ficheros de entrenamiento y no conoce three.js en general; no puede generar colores ni escenas nuevas.
- Contexto muy limitado: ventana deslizante de 128 tokens, insuficiente para tareas generales de generacion de codigo.
- Sin datos de licencia: la licencia no esta disponible, por lo que el uso comercial queda sin definir y requiere consultar al autor.
- Sin datos de idiomas: no se declaran idiomas soportados; el tokenizador es byte-level BPE y el contenido es codigo HTML.
- Riesgo de alucinacion fuera de distribucion: cualquier prompt distinto de los ocho inicios de fichero predefinidos producira salidas no verificadas.
- Orientado a demostracion: no dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, y no es adecuado para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StarpowerTechnology/WVY-Lilac
- Space oficial: https://huggingface.co/spaces/StarpowerTechnology/WVY-Lilac
