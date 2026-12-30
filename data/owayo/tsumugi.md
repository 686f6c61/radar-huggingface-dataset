# owayo/Tsumugi

## Resumen

Tsumugi (つむぎ) es un modelo compacto de conversion kana-kanji para escritura en japones, publicado por el usuario `owayo` en Hugging Face como `owayo/Tsumugi`. No es un modelo de proposito general: funciona como un clasificador/puntuador de candidatos dentro de Kanade IME, un teclado japones de escritorio (Windows y macOS) que compara las propuestas del motor Mozc usando la lectura y el contexto inmediatamente anterior al cursor. Su ejemplo canonico es distinguir si «のります» debe escribirse como «車に乗ります» o como «雑誌に載ります».

El artefacto distribuido es `tsumugi.gguf` en precision F16, con 66.507.360 bytes (unos 66 MB) y SHA-256 `7b06234057ac6446763d3f7a5acbba2cb275c5722d39df1fad8ef0f1c020f349`. La inferencia esta pensada para ejecutarse en la CPU del propio dispositivo, lo que encaja con un despliegue de teclado donde no hay GPU ni conexion necesaria. La ficha del modelo no publica arquitectura, numero de parametros ni ventana de contexto.

Su relevancia ahora es acotada pero clara: muestra un patron de IA embebida en herramientas de entrada, con requisitos de latencia muy bajos, licencia propia restrictiva y distribucion atada al instalador de la aplicacion. Es relevante para quien desarrolle IMEs, correctores ortograficos o herramientas de desambiguacion linguistica local en japones, y tambien como ejemplo de licencia especifica de modelo (Kanade Model License 1.0) con restricciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (unico fichero publicado) |
| Idiomas soportados | japones (ja) |
| Licencia | Kanade Model License 1.0 (license_name: kanade-model-1.0) |
| Formato de pesos | GGUF (`tsumugi.gguf`) |
| Version del modelo | Tsumugi 26.12.100 |
| Tamano del fichero | 66.507.360 bytes (F16) |
| SHA-256 | 7b06234057ac6446763d3f7a5acbba2cb275c5722d39df1fad8ef0f1c020f349 |
| Revision de app asociada | Kanade v26.12.108 |
| Inferencia | desactivada en Hugging Face (`inference: false`); ejecucion local en CPU |

## Arquitectura y entrenamiento

La informacion disponible sobre la arquitectura es practicamente nula: la model card no indica si es un transformer, un modelo recurrent, un clasificador de scoring ni su numero de capas o parametros. Si se deduce del formato de empaquetado que se trata de una red pequeña exportada a GGUF, pero cualquier detalle adicional seria especulacion.

Respecto al entrenamiento, tampoco hay datos: no se publican los tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF, DPO o ajuste supervisado. La model card remite a dos documentos del repositorio Kanade, `docs/llm.md` (metodo de puntuacion) y `docs/accuracy.md` (condiciones de medicion y resultados), ademas de `NOTICE.md`, que documenta fuentes y condiciones de uso de los materiales empleados en el entrenamiento. La tarea de inferencia concreta si esta explicada: el modelo compara las propuestas de Mozc a partir de la lectura y del contexto inmediatamente anterior al cursor, y devuelve la candidata preferida para que el IME la ofrezca primero.

## Capacidades

- Conversion kana-kanji en japones sobre el contexto inmediato previo al cursor: desambigua escrituras homofonas como «乗ります» frente a «載ります».
- Rankeo o comparacion de candidatas generadas por Mozc; el modelo no genera texto libre ni es un LLM conversacional autonomo.
- Funcionamiento con piezas de contexto locales muy cortas, orientado a latencia baja en teclado.
- Inferencia en CPU del dispositivo, sin dependencia de red.
- Integracion directa con Kanade IME en Windows y macOS mediante la opcion «AI conversion» (AI変換) en los ajustes de «input y conversion».
- No se documentan capacidades de tool calling, agentes, generacion de codigo, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Escritura cotidiana en japones en escritorio: al usar Kanade IME en Windows o macOS con la opcion «AI conversion» activada, Tsumugi reordena las candidatas de Mozc antes de mostrarlas, reduciendo errores de homofonos frecuentes en textos largos.
- Redaccion de documentos tecnicos o academicos en japones: el contexto inmediato permite distinguir terminos tecnicos con la misma lectura kanaekana; se beneficia de la baja latencia en CPU, requisito critico en un teclado.
- Integracion en herramientas de entrada propias: el fichero GGUF y el codigo de puntuacion documentado en `docs/llm.md` sirven de modelo de referencia si se esta construyendo un IME o corrector con ranking de candidatas de Mozc.
- Evaluacion de motores de conversion: el repositorio Kanade publica metodo y condiciones de medicion (`docs/accuracy.md`), lo que permite reproducir la evaluacion de Tsumugi frente a candidatas de Mozc en conjuntos propios.
- Despliegue de diccionarios o suites japonesas de una sola palabra por usuario: al pesar 66 MB y ejecutarse en CPU, encaja en entornos portatiles o corporativos con hardware modesto, sin GPU.
- Escenarios educativos o academicos no comerciales: la licencia autoriza uso no comercial y no lucrativo academico/educativo, lo que permite usarlo en aulas y proyectos de investigacion linguistica japonesa.
- Uso empresarial dentro del ecosistema oficial Kanade: la licencia admite explicitamente uso profesional cuando se realiza a traves de Kanade distribuido oficialmente, pensado para entornos corporativos de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `docs/accuracy.md` del repositorio Kanade v26.12.108 para ver las condiciones de medicion y resultados, pero estos no se recogen en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: no aplica; inferencia en CPU.
- Tamano del fichero: ~66 MB en F16, por lo que el consumo de memoria en inferencia es reducido y compatible con equipos de escritorio basicos.
- GPU recomendadas: no disponible (no se documenta soporte de aceleracion por GPU).
- Compatibilidad con GPU de consumo: no disponible; el diseno y la documentacion se centran en CPU.
- Plataformas de despliegue: Kanade IME en Windows y macOS mediante el instalador oficial; uso del fichero GGUF a traves de Kanade, que carga solo los pesos registrados.
- Latencia y throughput: no disponibles de forma numerica, si bien la model card indica que el diseno es para CPU en dispositivo, lo que implica latencias compatibles con un teclado.

## Comparativa con modelos similares

| Modelo | Tipo de tarea | Idioma | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tsumugi (owayo) | Puntuacion de candidatas kana-kanji para IME | japones | ~66 MB (F16 GGUF) | Kanade Model License 1.0 (uso personal no comercial y academicos; uso profesional solo via Kanade oficial) | Hugging Face, integrado en Kanade |
| Mozc | Motor de conversion kana-kanji | japones | no disponible | licencia propia de Mozc | distribucion independiente |
| Modelos comparables de ranking kana-kanji | no disponible | no disponible | no disponible | no disponible | no disponible |

Mozc no es un modelo equivalente en sentido estricto: es el generador de candidatas sobre el que Tsumugi opera, y su comparativa de tamano y arquitectura no se detalla en los datos disponibles. No se han proporcionado otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Sesgos: no disponibles; la model card no documenta analisis de sesgos.
- Riesgo de alucinacion en sentido de conversion erronea: la model card advierte explicitamente que si el candidato correcto no esta en las propuestas de Mozc, o si el contexto es corto, se producen conversiones incorrectas.
- Contexto limitado: el modelo usa la lectura y el contexto inmediatamente anterior al cursor; contextos largos o ambiguos pueden degradar la precision.
- Cobertura idiomatica: solo japones (`language: ja`); no se documentan otros idiomas.
- Restricciones de licencia: la Kanade Model License 1.0 permite uso personal no profesional y no lucrativo, uso academico y educativo no comercial, y uso profesional dentro de Kanade oficial. Otros usos profesionales o lucrativos fuera de Kanade oficial estan restringidos; hay que leer el texto completo antes de usar o redistribuir.
- Compatibilidad de versiones: Kanade carga solo pesos registrados; actualizar solo el modelo sin actualizar la aplicacion puede impedir su funcionamiento. El modelo corresponde a Kanade v26.12.108.
- Inferencia en Hugging Face desactivada (`inference: false`): no se puede probar en la pagina del modelo.
- Uso fuera del entorno Kanade: no se documenta una API de inferencia estandarizada ni parametros de decodificacion; el fichero GGUF solo tiene sentido con la aplicacion precedente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/owayo/Tsumugi
- Licencia: https://huggingface.co/owayo/Tsumugi/blob/main/LICENSE
- Aviso de materiales de entrenamiento: https://huggingface.co/owayo/Tsumugi/blob/main/NOTICE.md
- Checksums: https://huggingface.co/owayo/Tsumugi/blob/main/SHA256SUMS
- Repositorio Kanade IME: https://github.com/owayo/kanade-ime
- Documento de puntuacion (v26.12.108): https://github.com/owayo/kanade-ime/blob/v26.12.108/docs/llm.md
- Medicion y evaluacion (v26.12.108): https://github.com/owayo/kanade-ime/blob/v26.12.108/docs/accuracy.md
- Release Kanade v26.12.108: https://github.com/owayo/kanade-ime/releases/tag/v26.12.108
