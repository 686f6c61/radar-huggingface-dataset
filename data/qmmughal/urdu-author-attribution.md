# qmmughal/urdu-author-attribution

## Resumen

`qmmughal/urdu-author-attribution` es un clasificador de atribución de autoría para literatura clásica en urdu, desarrollado por el usuario qmmughal. No es un modelo neuronal generativo: se trata de un pipeline clásico de scikit-learn que combina vectorización TF-IDF sobre n-gramas de caracteres y palabras con un clasificador `LinearSVC` calibrado, capaz de distinguir entre 151 autores clásicos (Iqbal, Ghalib, Mir Taqi Mir, Imam Ahmed Raza Khan Barelvi, Manto, entre otros).

El modelo resuelve un problema concreto de estilometría: dada una composición en urdu (ghazal, naat, poesía o prosa), predice el autor más probable con precisión Top-1 del 87,68% en test. Su relevancia práctica radica en dos decisiones de ingeniería: el almacenamiento "zero-pickle" en NumPy comprimido (23,2 MB) que elimina riesgos de seguridad y bloqueos de versión de scikit-learn, y su ligereza extrema, que permite ejecutarlo en CPU sin GPU.

El contexto de entrenamiento es el dataset `qmmughal/urdu-open-literature` (configuración `author_attribution`, v1.1), con particiones deterministas sin solapamiento: 7.596 muestras de entrenamiento, 992 de validación y 958 de test. La licencia es CC BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF (120.000 características) + LinearSVC calibrado (softmax con temperatura T=12,0) |
| Parametros totales | No es una red neuronal; pesos en `weights.npz` de 23,2 MB (coef en float16, intercept e IDF en float32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificador por documento; sin ventana de contexto definida) |
| Tipos de cuantizacion | No aplica; almacenamiento en float16/float32 en NumPy comprimido |
| Idiomas soportados | Urdu (ur) |
| Licencia | CC BY-SA 4.0 (código `train.py` e `inference.py` también bajo MIT) |
| Formato de pesos | `weights.npz` + `vocab.json`, `labels.json`, `config.json` (sin pickle) |

## Arquitectura y entrenamiento

El pipeline extrae 120.000 características mediante TF-IDF sublineal: 80.000 n-gramas de caracteres (`char_wb`, rango 2–5), pensados para capturar sufijos de rima y métrica (*radeef*/*qafiya*), morfología y ortografía; y 40.000 n-gramas de palabras (rango 1–2) para firmas léxicas e imaginería. Sobre esas características se entrena un `LinearSVC` con `C=1.5` y ponderación de clases equilibrada, cuyas salidas se convierten en probabilidades mediante una softmax calibrada con temperatura `T=12,0`, ajustada minimizando la NLL de validación (0,5220).

El entrenamiento se realizó sobre `qmmughal/urdu-open-literature` (configuración `author_attribution`, v1.1), con 151 clases y particiones deterministas sin solapamiento. La versión v1.1 incorporó 103 obras deduplicadas de *Hadaiq-e-Bakhshish* de Imam Ahmed Raza Khan Barelvi (el autor número 16 más representado del corpus). No se emplearon técnicas de RLHF, DPO ni ajuste generativo: es un clasificador supervisado clásico. La serialización "zero-pickle" evita riesgos de ejecución arbitraria y dependencias estrictas de versión de scikit-learn.

## Capacidades

- Clasificación de autoría entre 151 autores clásicos en urdu, con predicciones Top-1, Top-3 y Top-5.
- Estilometría sobre poesía (ghazal, naat) y prosa clásica en urdu.
- Detección de firmas estilísticas: rima, métrica, morfología y léxico característicos.
- Salida con puntuaciones de probabilidad calibradas (softmax con temperatura).
- Ejecución en CPU sin GPU, con huella de 23,2 MB.
- Carga segura sin pickle mediante `weights.npz` y ficheros JSON.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto.

## Casos de uso

- Digitalización y catalogación de archivos literarios: al procesar corpus escaneados de poesía clásica urdu, el modelo asigna autor a cada pieza y permite reconstruir colecciones dispersas o sin metadatos.
- Verificación de atribuciones en ediciones críticas: investigadores pueden contrastar hipótesis de autoría sobre manuscritos anónimos obteniendo un ranking Top-5 con probabilidades calibradas.
- Detección de atribuciones erróneas en antologías: un pipeline editorial puede marcar poemas cuya predicción Top-1 difiere del autor declarado para revisión humana.
- Filtrado y organización de datasets literarios: al construir corpus de entrenamiento para modelos generativos en urdu, el clasificador etiqueta automáticamente autor y permite balancear clases.
- Sistemas de recomendación literaria: dado un poema, se identifica el autor y se sugiere obra relacionada del mismo poeta o de la misma escuela estilística.
- Análisis de evolución estilística: agrupando predicciones sobre corpus diacrónicos se estudian cambios de estilo entre autores y épocas de la literatura urdu clásica.
- Aplicaciones educativas: herramientas que muestran al estudiante qué rasgos estilísticos llevan al modelo a atribuir un texto a Ghalib, Mir o Iqbal.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre `qmmughal/urdu-open-literature`, configuración `author_attribution`, 151 clases:

| Split | Muestras | Top-1 | Top-3 | Top-5 | Macro F1 | Weighted F1 |
|---|---:|---:|---:|---:|---:|---:|
| Validación | 992 | 89,62% | 93,95% | 95,26% | 0,8348 | 0,8908 |
| Test | 958 | 87,68% | 93,53% | 94,89% | 0,8269 | 0,8742 |

Rendimiento específico de Imam Ahmed Raza Khan Barelvi en test (`support = 8`): precisión 88,89%, recall 100,00% (8/8), F1 0,9412.

## Requisitos de hardware

- VRAM: no requiere GPU; ejecución íntegra en CPU.
- Huella en disco: 23,2 MB para `weights.npz` más los ficheros JSON de vocabulario, etiquetas y configuración.
- RAM estimada: del orden de cientos de MB durante la carga del vocabulario TF-IDF y la inferencia (no se publica cifra exacta).
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo consumer, incluidos Raspberry Pi y portátiles básicos.
- Despliegue: mediante `scikit-learn` y el módulo `inference.py` incluido en el repositorio; no es compatible con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia y throughput: no publicados; por la naturaleza del pipeline TF-IDF + LinearSVC se espera del orden de milisegundos por documento en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qmmughal/urdu-author-attribution` | TF-IDF + LinearSVC | 151 autores clásicos urdu | No aplica | CC BY-SA 4.0 | Hugging Face |
| Modelos de autoría en inglés (p. ej. enfoques estilométricos con TF-IDF + SVM) | TF-IDF + clasificador lineal | Variable | No aplica | Variable | No disponible en la información proporcionada |
| LLMs multilingües (p. ej. modelos generativos con soporte urdu) | Transformer generativo | No específico de autoría | Decenas de miles de tokens | Variable | No disponible en la información proporcionada |

No se dispone de datos comparativos publicados frente a alternativas concretas de atribución de autoría en urdu; la comparativa se limita a categorías generales.

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como `verified: false`; no han sido verificados de forma independiente.
- Los seudónimos (*takhallus*) presentes en el último pareado (*maqta*) de ghazals y naats pueden influir en la predicción; pareados aislados de 1–2 líneas sin *takhallus* son intrínsecamente más difíciles y suelen situar al poeta real en Top-3 o Top-5.
- Cobertura limitada a 151 autores clásicos o de dominio público con al menos 20 obras en el dataset; autores modernos fuera de ese conjunto no pueden predecirse.
- Sesgo hacia autores con mayor representación en el corpus, pese al equilibrado de clases del `LinearSVC`.
- Riesgo de falsos positivos cuando el texto pertenece a un autor fuera del conjunto de etiquetas: el modelo forzará una asignación entre las 151 clases.
- Licencia CC BY-SA 4.0: el uso comercial es posible pero exige atribución y compartir derivados bajo la misma licencia; el código `train.py` e `inference.py` está disponible bajo MIT.
- No es un modelo generativo: no produce texto, no admite instrucciones en lenguaje natural ni razonamiento; solo clasifica.
- Dependencia de la tokenización y normalización del urdu; variantes ortográficas o transliteraciones pueden degradar la precisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qmmughal/urdu-author-attribution
- Dataset de entrenamiento: https://huggingface.co/datasets/qmmughal/urdu-open-literature
- Corpus de Imam Ahmed Raza Khan Barelvi: https://huggingface.co/datasets/qmmughal/ahmed-raza-khan-urdu-corpus
- Demo en vivo (Space): https://huggingface.co/spaces/qmmughal/urdu-open-suite
