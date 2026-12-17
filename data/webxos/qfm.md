# webxos/qfm

## Resumen

QFM (Quantum Frequency Modulator) es un agente de generacion de texto en un unico archivo HTML desarrollado por el usuario webxos. No es un modelo de lenguaje con pesos entrenados en el sentido convencional: no incluye parametros, no usa matrices de atencion y no requiere GPU. En su lugar, implementa un predictor de siguiente token basado en n-gramas (unigramas, bigramas, trigramas y skip-grams), etiquetado POS, resonancia y un conjunto de palabras calientes, combinado con un campo de interferencia de tamano fijo (LATTICE_N = 256) que mapea palabras de contenido a frecuencias entre 80 Hz y 1600 Hz (hasta 4800 Hz forzadas).

El sistema pre-tokeniza el prompt, consulta fuentes OSINT de una lista blanca (Dictionary API, Datamuse, Wikipedia, DuckDuckGo y, opcionalmente, Pollinations como "PRE-LLM race") y construye un corpus de evidencia local antes de generar. La seleccion de tokens se sesga mediante un colapso espectral (DFT) sobre el patron de interferencia acumulado, creando un bucle audio-visual-linguistico en tiempo real con cuatro osciladores WebAudio.

Su relevancia es experimental y conceptual: propone una alternativa a la matriz de atencion cuadratica mediante un campo de interferencia de tamano constante, empaquetada como PWA sin dependencias y con persistencia en IndexedDB. No dispone de descargas ni de resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente de lattice inspirado en cuantica: predictor n-grama/POS/resonancia + campo de interferencia de frecuencias (LATTICE_N = 256), sin matrices de atencion |
| Parametros totales | No disponible (no hay pesos de modelo; el sistema es un archivo HTML con logica de prediccion) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no hay pesos que cuantizar) |
| Idiomas soportados | No disponible (las fuentes OSINT son principalmente en ingles) |
| Licencia | MIT |
| Formato de pesos | No disponible (single-file HTML; sin safetensors ni GGUF) |

## Arquitectura y entrenamiento

QFM no se entrena con un corpus masivo ni con tecnicas de RLHF o DPO. Su "conocimiento" proviene de tres capas: (1) un predictor estadistico local con unigramas, bigramas, trigramas, skip-grams, POS y resonancia; (2) un conjunto de palabras calientes y relacionadas; y (3) evidencia recuperada en tiempo de ejecucion desde fuentes OSINT de lista blanca (Dictionary API, Datamuse, Wikipedia, DuckDuckGo) con cache en IndexedDB. Opcionalmente, un "PRE-LLM race" consulta tres modelos gratuitos via Pollinations (openai, mistral, llama).

La innovacion tecnica declarada es sustituir la atencion softmax por un campo de interferencia de frecuencias de tamano fijo. Cada palabra de contenido se mapea a una frecuencia; cuatro osciladores (Kick-off, Next-Token x3, Lattice y Superposition) generan patrones de interferencia que se acumulan en un vector de firma con decaimiento. Un colapso espectral mediante DFT obtiene la frecuencia dominante, el centroide, la dispersion y estadisticas de pico, y sesga la seleccion del siguiente token hacia el bin dominante. El autor presenta una tabla de correspondencias entre transformer clasico y QFM (atencion softmax frente a picos de interferencia de osciladores, proyecciones QKV frente a frecuencias y parciales, stream residual frente a acumulador de firma con decaimiento).

## Capacidades

- Generacion de texto en un unico archivo HTML, ejecutable en navegador, sin build step ni dependencias.
- Funcionamiento offline tras la primera carga (PWA con persistencia en IndexedDB).
- Recuperacion de evidencia desde fuentes OSINT de lista blanca con atribucion de fuentes.
- Interfaz audio-reactiva con cuatro osciladores en vivo, forma de onda maestra y banda de frecuencia en tiempo real.
- Grafo de secuencia con linea temporal de tokens predichos y iluminacion de picos.
- Modo AUTO con deduplicacion entre ciclos, novedad espectral y rescate por parafraseo; bucle recursivo de ramificacion espectral.
- Modo profundo de dos pasadas y diagnostico "What-If" siempre activo.
- Control de volumen maestro con persistencia y soporte de teclado (slider ARIA).
- Soporte movil con safe-area.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio de entrada ni modo de razonamiento tipo thinking.

## Casos de uso

- Prototipado de interfaces de generacion de texto en navegador: al ser un unico HTML sin dependencias, se puede desplegar en cualquier servidor estatico o abrir localmente para experimentar con generacion asistida por evidencia OSINT sin infraestructura de GPU.
- Demostraciones educativas de alternativas a la atencion: el mapeo explicito entre componentes de transformer y componentes de lattice lo hace util para explicar conceptos de atencion, interferencia y colapso espectral en un aula o taller.
- Exploracion OSINT asistida: el fan-out a Dictionary API, Datamuse, Wikipedia y DuckDuckGo con lista blanca y puerta de validacion (ratio de prompt y ratio de evidencia con atribucion) sirve para generar borradores anclados en fuentes citables.
- Aplicaciones audio-reactivas: los cuatro osciladores y la banda de frecuencia en vivo permiten construir visualizaciones o instalaciones donde la generacion de texto y el audio estan acoplados.
- Herramienta offline de primera linea: la PWA con cache en IndexedDB funciona tras la primera carga, adecuada para entornos con conectividad intermitente donde se quiera un asistente ligero de borradores.
- Banco de pruebas de investigacion sobre prediccion de siguiente token sin pesos: util para comparar heuristicas (n-gramas, POS, resonancia, hot-set) frente a modelos neuronales en tareas acotadas y con evidencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni metricas equivalentes, y el autor no reporta latencia ni throughput medidos.

## Requisitos de hardware

- VRAM: no aplica; el sistema no usa GPU ni pesos de modelo.
- GPU recomendadas: no aplica; la inferencia ocurre en el navegador.
- Compatibilidad consumer: funciona en cualquier navegador moderno con soporte de WebAudio, IndexedDB y PWA; no se especifican minimos de CPU ni memoria.
- Opciones de despliegue: archivo HTML unico servido estaticamente o abierto localmente; PWA instalable; no hay soporte para vLLM, llama.cpp, Ollama ni TGI porque no existen pesos.
- Latencia y throughput: no disponibles; dependen de la latencia de las fuentes OSINT externas y del coste de la DFT sobre LATTICE_N = 256.

## Comparativa con modelos similares

No disponible. QFM no es comparable en parametros, contexto ni rendimiento con modelos de lenguaje con pesos (por ejemplo, familias de transformers abiertos), ya que no entrena ni distribuye pesos. La comparativa mas cercana es conceptual, frente a un transformer clasico, y la ofrece el propio autor en su tabla de correspondencias (atencion softmax frente a picos de interferencia, QKV frente a frecuencias y parciales, stream residual frente a acumulador de firma, logits frente a resonancia/bigrama/POS/hot-set, muestreo softmax frente a colapso espectral).

## Limitaciones y advertencias

- No es un modelo de lenguaje entrenado: la calidad de generacion depende de heuristicas n-grama y de evidencia externa, no de pesos aprendidos; no hay garantia de coherencia a largo plazo.
- Dependencia de red: las fuentes OSINT (Dictionary API, Datamuse, Wikipedia, DuckDuckGo) y el "PRE-LLM race" via Pollinations requieren conectividad; el modo offline solo dispone de la cache IndexedDB previa.
- Idiomas: las fuentes OSINT son principalmente en ingles; no se documenta soporte multilingue.
- Riesgo de alucinacion: aunque existe una puerta de validacion con ratio de prompt y ratio de evidencia, el predictor local puede generar texto no respaldado por las fuentes; la atribucion de fuentes no elimina el riesgo.
- Sesgos: no se documentan evaluaciones de sesgo; el comportamiento hereda los sesgos de las fuentes consultadas y de las listas de palabras calientes.
- Privacidad: las consultas se envian a servicios externos de lista blanca; no hay garantia de que no se registren.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte; el proyecto tiene 0 descargas y 1 like en Hugging Face, lo que indica ausencia de validacion comunitaria.
- Etiquetas de razonamiento: no se mencionan etiquetas think en la model card.
- Documentacion incompleta: no hay pipeline declarado, no se listan idiomas y no existen benchmarks; la evaluacion independiente es imprescindible antes de cualquier uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/webxos/qfm
- PDF de investigacion (QLM/QRHM/QFM Research Compilation, noviembre 2026): https://huggingface.co/webxos/qfm-v1/blob/main/QLM_QRHM_QFM_Research_Compilation_November_2026.pdf
- Licencia MIT: https://opensource.org/licenses/MIT
- Fuentes OSINT referenciadas en la model card: dictionaryapi.dev, datamuse, Wikipedia, DuckDuckGo, Pollinations
