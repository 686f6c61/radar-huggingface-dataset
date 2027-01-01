# victorucd/minigolfo-ns5-conjunta-compuerta-s101

## Resumen

`victorucd/minigolfo-ns5-conjunta-compuerta-s101` es un repositorio de pesos derivado del proyecto Minigolfo de cervanteslabs/parametro-golfo, publicado por el usuario victorucd bajo licencia Apache 2.0. Se trata de un ensamblaje ("corte") que combina los pesos del modelo moe128g-ns5-memoria-conjunta-interp de Neorichi con el código de modelado y la configuración de minigolfo-frases-compuerta-s101 de CalvoSeko, incorporando una memoria de frases reconstruida a partir de la partición oficial de entrenamiento y una compuerta de 483 valores.

El modelo se orienta a lenguas peninsulares: castellano, catalán, gallego y euskera. No se ha entrenado ni ajustado nada específicamente para este repositorio: los pesos y el código provienen íntegramente de los cortes referenciados, con una interpolación de pesos en el checkpoint `ck_100` (0,8·W(ck_100) + 0,2·W(ck_075)). El repositorio ocupa 25,1 GB en safetensors y su carga requiere `trust_remote_code=True`.

Su relevancia es acotada: es un experimento reproducible de composición de técnicas (MoE, memoria de frases, pares BPE y compuerta) sobre una base común, con cero descargas y cero likes en el momento de la consulta. No dispone de model card con especificaciones completas de arquitectura, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre del corte sugiere mezcla de expertos, MoE; sin confirmación en la información proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión estándar; no se documentan versiones cuantizadas) |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` por corte) y código de modelado en Python (`modeling_w7ngj.py`, `config.json`) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del transformer ni los datos de entrenamiento (tamaño del corpus, número de tokens, composición, uso de RLHF o DPO). El repositorio declara explícitamente que "no se ha entrenado ni ajustado nada": los pesos provienen del modelo moe128g-ns5-memoria-conjunta-interp de Neorichi (PR #285–#287), con una interpolación en el corte `ck_100` que mezcla el 80 % de los pesos del checkpoint 100 con el 20 % de los del checkpoint 75.

Sobre esa base se superpone el código de modelado y la configuración de frases-compuerta-s101 de CalvoSeko (PR #283/#284), que aporta una memoria de frases construida a partir de la partición oficial de entrenamiento, pares BPE y una compuerta de 483 valores. La primera inferencia reconstruye en CPU el índice de frases a partir de dicha partición, proceso que requiere aproximadamente 32 GB de RAM y verifica una huella de integridad. La compuerta se usa tal como se publicó: fue ajustada por su autor sobre otra red (moe128-memoria-conjunta, PR #267/#268) y aquí no se reajusta. El desarrollo contó con asistencia de IA.

## Capacidades

- Generación de texto en castellano, catalán, gallego y euskera.
- Mecanismo experimental de memoria de frases: reconstruye un índice de frases en CPU a partir de la partición de entrenamiento y aplica una compuerta de 483 valores para condicionar la generación.
- Uso de pares BPE según el código heredado de frases-compuerta-s101.
- Capacidad de razonamiento, código, matemáticas o visión: no disponible (no se documenta).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a los cuatro idiomas declarados (es, ca, gl, eu); no se garantiza soporte fuera de ellos.

## Casos de uso

- Investigación sobremodelos composicionales: sirve como banco de pruebas para evaluar el efecto de combinar una base MoE con memoria de frases y compuerta, aislando cada componente mediante los cortes y PR de origen.
- Reproducibilidad de experimentos: el repositorio permite reproducir el ensamblaje exacto y verificar la huella del índice de frases, por lo que es útil para validar resultados de los PR #267 a #287 del proyecto parametro-golfo.
- Generación de texto en lenguas iberorromances: puede emplearse para tareas de continuación o generación en castellano, catalán y gallego, siempre que el entorno disponga de ~32 GB de RAM para la primera inferencia.
- Prototipado local con Hugging Face Transformers: al cargarse con `trust_remote_code=True`, encaja en pipelines de experimentación que ya usan la librería de Transformers.
- Evaluación de la compuerta heredada: permite medir el comportamiento de una compuerta ajustada en una red distinta cuando se aplica sobre esta combinación de pesos, lo que resulta útil para estudiar su generalización.
- No se recomienda su uso como servicio orientado a producción: no hay benchmarks, ni pipeline declarado, ni datos de latencia o throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica únicamente que "el examen no se ha usado para ajustar ni para elegir nada", sin especificar qué examen ni qué valores se obtuvieron.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 25,1 GB en safetensors, de modo que la inferencia en precisión nativa requiere del orden de 25 GB o más de memoria, función de la arquitectura y del número de parámetros no documentado.
- RAM en CPU: aproximadamente 32 GB para la primera inferencia, necesaria para reconstruir y verificar el índice de frases.
- GPU recomendadas: no disponibles; por tamaño de pesos, se situaría en el rango de GPU con 24–80 GB (A100 40/80 GB, H100, o una RTX 4090 de 24 GB en caso de caber con precisiones menores).
- Cabe en GPU de consumo: no disponible; conviene verificar el tamaño real del checkpoint al descargarlo.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True` es la única vía documentada. No se indican soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| victorucd/minigolfo-ns5-conjunta-compuerta-s101 | no disponible | no disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| neorichi/minigolfo-moe128g-ns5-memoria-conjunta-interp-s101 | no disponible | no disponible | no disponible | Hugging Face |
| calvoseko/minigolfo-frases-compuerta-s101 | no disponible | no disponible | no disponible | Hugging Face |
| gli altri cortes del proyecto parametro-golfo | no disponible | no disponible | no disponible | GitHub (cervanteslabs/parametro-golfo) |

No se dispone de datos de parámetros, contexto ni benchmarks para ninguno de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye model card detallada: faltan arquitectura, número de parámetros, contexto y datos de entrenamiento, lo que impide evaluar su idoneidad técnica sin inspeccionar directamente `config.json` y `modeling_w7ngj.py`.
- Es un ensamblaje experimental sin entrenamiento ni ajuste propios; la compuerta de 483 valores se hereda de otra red y no se ha reajustado aquí, por lo que su comportamiento no está validado en esta combinación.
- La primera inferencia exige aproximadamente 32 GB de RAM en CPU para reconstruir el índice de frases, lo que limita su uso en máquinas de gama baja.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código Python del repositorio; conviene revisar `modeling_w7ngj.py` antes de desplegarlo.
- La licencia Apache 2.0 permite uso comercial, pero no hay benchmarks publicados ni pipeline declarado que respalden el rendimiento.
- No hay evidencia de soporte fuera de es, ca, gl y eu, ni de capacidades de tool calling, agentes o multimodalidad.
- Riesgo de alucinación y sesgos no evaluados: no se ha documentado ningún análisis al respecto.
- El tamaño del repositorio (25,1 GB) y las cero descargas indican un experimento reciente (creado el 2026-12-31) sin validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/victorucd/minigolfo-ns5-conjunta-compuerta-s101
- Repositorio parametro-golfo: https://github.com/cervanteslabs/parametro-golfo
- Modelo base (Neorichi): https://huggingface.co/neorichi/minigolfo-moe128g-ns5-memoria-conjunta-interp-s101
- Modelo de código y compuerta (CalvoSeko): https://huggingface.co/calvoseko/minigolfo-frases-compuerta-s101
