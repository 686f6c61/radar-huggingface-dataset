# pearsonkyle/magika-safety

## Resumen

`pearsonkyle/magika-safety` es un modelo derivado de Google Magika, la herramienta de detección de tipos de fichero basada en contenido, publicado por el usuario pearsonkyle el 24 de diciembre de 2026. El repositorio no contiene un modelo de lenguaje generativo, sino un artefacto de clasificación en formato ONNX con pesos `onnxruntime-web` y una librería de acompañamiento en Python y JavaScript denominada `magika`. Su objetivo es responder a dos preguntas de seguridad: si un fichero es realmente lo que su extensión afirma ser y si contiene programas o archivos ocultos sospechosos.

La modificación principal consiste en refitear la última capa del clasificador original para añadir dos etiquetas nuevas, `avi` y `unknown` (para ficheros que parecen empalmados o contaminados). En paralelo, el repositorio incluye reglas estrictas de validación por formato de vídeo y subtítulos, un escáner de fichero completo (en lugar del muestreo de los primeros y últimos 1 KB del Magika original) y comprobaciones de indicios de malware en scripts, programas, atajos, PDF y ficheros de Office.

Es relevante porque el Magika original no dispone de etiqueta para vídeo AVI (responde `wav` o `unknown`) y solo inspecciona un pequeño fragmento del fichero, lo que permite esconder cargas maliciosas en el cuerpo. Este parche reconoce 620 de 620 ficheros AVI de prueba (0 en el original) y detecta 900 de 900 programas y archivos ocultos cuando se usa la función `check()`, no el modelo aislado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de tipo de fichero basado en Magika original, con última capa refiteada y exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de ficheros, sin ventana de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificador de formatos, no multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, compatible con `onnxruntime-web` y `onnxruntime` |
| Tamaño del repositorio | 0.0 GB |
| Librería | `magika` |
| Descargas | 0 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo no es un transformer de lenguaje, sino un clasificador de tipos de contenido derivado de Magika de Google. La model card indica que la única modificación sobre los pesos originales es un refit de la última capa para añadir las etiquetas `avi` y `unknown`, señalando explícitamente "original weights changed: none". No se describe la arquitectura interna del backbone ni el número de parámetros, y el repositorio se publica en formato ONNX para su uso desde Python y desde JavaScript mediante `onnxruntime-web`.

El entrenamiento o refit se apoya en un conjunto de evaluación citado en la model card: 15 762 ficheros auténticos, sobre los que el modelo refiteado difiere del Magika original en 4 casos (tres plantillas SNMP y un `.jmod` de Java), frente a 52 divergencias en la versión anterior. Se menciona también la corrección de un fallo previo donde 8 de 318 sonidos reales de videojuegos se clasificaban como `unknown`. No se informan detalles sobre la composición del dataset de entrenamiento más allá del nombre de la herramienta base, ni si hubo fases de ajuste supervisado adicionales. El modelo no incluye etapa de RLHF ni DPO al no ser un modelo generativo.

## Capacidades

- Detección de tipo de fichero a partir del contenido real, independientemente de la extensión, mediante clasificación en etiquetas de Magika.
- Reconocimiento de formato AVI como etiqueta nueva (620 de 620 ficheros AVI de prueba identificados, frente a 0 en el Magika original).
- Detección de ficheros empalmados o contaminados mediante la etiqueta `unknown`.
- Reglas de validación estrictas por formato para vídeo y subtítulos (`formats.py`).
- Escáner de fichero completo más allá de los primeros y últimos 1 KB (`embedded.py`), capaz de localizar programas y archivos ocultos en el cuerpo del fichero.
- Comprobación de indicios de malware en programas, scripts, atajos, PDF y ficheros de Office (`suspect.py` y `js/suspect.mjs`), con explicación del motivo.
- Ampliación de formatos cubiertos por el escáner: OGG, FLAC, WebP, glTF/GLB, KTX2 y WASM.
- Pesos distribuidores compatibles con Python (`magika==1.0.3`) y JavaScript del navegador (`onnxruntime-web`).
- Endurecimiento de rendimiento en la comprobación de páginas web en subtítulos, con regex lineales en lugar de cuadráticas (dos regex llegaban a tardar 26 s sobre 80 KB de `<`).
- No es un antivirus ni un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, ni tiene capacidades multilingües.

## Casos de uso

- Validación de descargas de vídeo antes de servir o procesar: un fichero llamado `movie.mkv` que en realidad es un ejecutable ELF o un script PowerShell se detiene con el flujo `check()` antes de su consumo por el reproductor.
- Criba de archivos multimedia recibidos por usuarios en plataformas de compartición: las reglas por formato de vídeo y subtítulos detectan subtítulos que contienen etiquetas web o código incrustado, así como AVI renombrados.
- Búsqueda de payloads ocultos en ficheros grandes: `embedded.py` reexamina todo el fichero y devuelve la posición del byte, útil para forense de muestras en un SOC.
- Análisis de archivos ofimáticos sospechosos en correo: `suspect.py` señala trucos conocidos en PDF y ficheros de Office y explica el motivo, adecuado para enriquecer colas de triaje.
- Verificación de integridad de paquetes y artefactos WASM: la inclusión de WASM, KTX2 y glTF/GLB en el escáner permite auditar pipelines de activos web.
- Endurecimiento de frontales JavaScript: los ficheros `js/suspect.mjs` y el ONNX en `onnxruntime-web` permiten validar cargas de usuario en el propio navegador sin servidor.
- Comprobación de episodios antiguos de series en AVI: la nueva etiqueta `avi` evita que el clasificador los marque como `wav` o `unknown` y permite aplicar reglas de formato específicas.

## Benchmarks y rendimiento

| Prueba | Resultado del refit | Magika original |
|---|---|---|
| Ficheros AVI reconocidos | 620 de 620 | 0 de 620 |
| Programas y archivos ocultos detectados con `check()` | 900 de 900 | no disponible |
| Divergencias sobre 15 762 ficheros auténticos | 4 (0.025 %) | n/a (referencia) |
| Ficheros empalmados detectados solo con el modelo | 38 % | 35 % (45 % en la versión anterior del refit) |
| Sonidos de videojuegos clasificados como `unknown` | 0 de 318 | 8 de 318 en la versión anterior |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no ser un modelo generativo.

## Requisitos de hardware

- Es un clasificador ONNX de pequeño tamaño; la model card no publica el tamaño de pesos exacto ni una cifra de VRAM.
- El tamaño del repositorio es 0.0 GB según los metadatos, por lo que cabe holgadamente en CPU y en GPU consumer.
- Despliegue recomendado: Python con `magika==1.0.3` y `huggingface_hub` para descarga, o JavaScript en navegador mediante `onnxruntime-web`.
- No requiere GPU para inferencia; debajo del clasificador, la carga principal es I/O del escáner de fichero completo.
- Latencia: la model card menciona específicamente 26 s para 80 KB de `<` con las regex cuadráticas anteriores, ahora corregidas a lineales; no publica cifras de throughput.
- Los módulos `formats.py` y `embedded.py` funcionan sin el modelo, solo con Python estándar.

## Comparativa con modelos similares

| Modelo | Propósito | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| Magika original (Google) | Detección de tipo de fichero basada en contenido | Apache 2.0 | Librería pública `magika` | Sin etiqueta AVI; muestrea solo 1 KB al inicio y al final |
| `pearsonkyle/magika-safety` (este) | Detección de tipo + escaneo de fichero completo + indicios de malware | Apache 2.0 | Hugging Face | Refit de la última capa, reglas y escáner añadidos |
| Librería `filetype` (Python) | Detección por firmas mágicas | MIT | PyPI | Basada en reglas, sin modelo ni escáner de payloads |
| `python-magic` (libmagic) | Detección por firmas | BSD-like | PyPI | Estándar de facto, sin detección de incrustaciones |

## Limitaciones y advertencias

- No es un antivirus. La propia model card indica explícitamente "not a virus scanner" y que ninguna de las comprobaciones puede garantizar que un vídeo auténtico esté libre de exploits.
- El modelo aislado detecta solo el 38 % de los ficheros empalmados; hay que usar `check()` para aprovechar las reglas y el escáner. El refit es más estricto con formato pero detecta menos ficheros empalmados que la versión anterior (45 % → 38 %).
- El clasificador sigue teniendo divergencias frente al Magika original sobre ficheros legítimos (4 de 15 762 en la evaluación), incluidos tres PDF de plantilla SNMP y un `.jmod` de Java.
- No hay datos de sesgos ni de comportamiento multilingüe porque el modelo no procesa lenguaje natural.
- Al ser un refit sobre los pesos de Magika, cualquier uso en producción debe auditarse contra el checkpoint original para detectar regresiones no documentadas más allá del conjunto de 15 762 ficheros.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero implica atribución y mantenimiento del aviso de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/pearsonkyle/magika-safety
- Repositorio de Magika (Google): https://github.com/google/magika
- Paquete Python `magika`: https://pypi.org/project/magika/
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
