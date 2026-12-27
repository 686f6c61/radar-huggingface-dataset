# simonlesaumon/Eloquence-TTS-SynPaFlex-pilot

## Resumen

Éloquence-TTS-SynPaFlex-pilot es un piloto de modelo acústico para síntesis de voz en francés desarrollado por el usuario simonlesaumon. Su función es predecir un espectrograma Mel a partir de fonemas franceses alineados y de sus duraciones, es decir, cubre únicamente la etapa acústica de una cadena TTS completa. No es un modelo de texto a voz de extremo a extremo: no incluye fonemización ni vocoder, que serían necesarios para producir audio final.

Arquitectónicamente se trata de una red neuronal de tipo Transformer con dos bloques por pila y una anchura de 128, entrenada sobre datos derivados del corpus SynPaFlex (francés). El contexto, el número de parámetros y los formatos de cuantización no están documentados en la model card. Su relevancia es limitada por ahora: el repositorio contiene el código del piloto y un protocolo de reproducción reproducible, pero con solo 24 extractos de entrenamiento y 8 de validación, lo que lo sitúa como una prueba de concepto experimental más que como un modelo listo para producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, 2 bloques por pila, anchura 128 |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenamiento e inferencia en CPU con PyTorch 2.5.1+cpu) |
| Idiomas soportados | Francés (fr) |
| Licencia | No disponible para el modelo; el corpus fuente SynPaFlex es CC BY-NC-SA 2.0 |
| Formato de pesos | No disponible (checkpoints PyTorch `run/latest.pt`) |

## Arquitectura y entrenamiento

El modelo es una red Transformer para predicción acústica: recibe fonemas franceses alineados con sus duraciones y genera un espectrograma Mel de 80 bandas. El procesado de audio convierte el señal a mono a 22 050 Hz y calcula el Mel con FFT de 1 024 puntos y paso de 256 muestras. La red "Voice" tiene dos bloques Transformer por pila y una anchura de 128. La función de pérdida combina el error absoluto sobre el Mel logarítmico, sus diferencias temporales y un error cuadrático sobre las duraciones logarítmicas.

El entrenamiento se realizó sobre el corpus SynPaFlex (datasets-CNRS/synpaflex-corpus), concretamente con 24 extractos de *La Fille du pirate* para entrenamiento y 8 de *Voyage au centre de la Terre* para validación. El piloto ejecuta 100 pasos como máximo en CPU con semilla 42, usando Python 3.12.3, PyTorch 2.5.1+cpu, NumPy 2.1.3, SciPy 1.14.1 y SoundFile 0.13.1. No consta información sobre técnica de entrenamiento adicional (RLHF, DPO, etc.) ni sobre decodificación especulativa u otras innovaciones.

## Capacidades

- Predicción de espectrograma Mel a partir de fonemas franceses alineados y sus duraciones.
- Modelado de duraciones logarítmicas de forma conjunta con el espectrograma.
- Producción de representaciones acústicas intermedias para una posterior etapa de vocoder (no incluida).
- Procesamiento de audio a 22 050 Hz en mono con 80 bandas Mel.
- Soporte de entrenamiento e inferencia en CPU con dependencias fijadas.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- No realiza texto a fonemas (falta la etapa de fonemización).

## Casos de uso

- Investigación en síntesis acústica en francés: el piloto sirve como base reproducible para experimentar con arquitecturas Transformer pequeñas sobre SynPaFlex, con un protocolo de verlose y 100 pasos de entrenamiento documentado.
- Generación de espectrogramas de referencia: permite obtener representaciones Mel para comparar frente a otros modelos acústicos en un conjunto de validación controlado (8 extractos).
- Estudio de pérdidas multiobjetivo: la combinación de error absoluto en Mel logarítmico, diferencias temporales y error cuadrático en duraciones logarítmicas puede servir de banco de pruebas para funciones de pérdida alternativas.
- Reproducción de pipelines científicos: los scripts `extract_synpaflex.py` y `run_cpu.sh` permiten replicar el flujo completo en Linux x86-64 con dependencias fijadas, útil para validar resultados de investigación.
- Análisis de calidad acústica en entornos con recursos limitados: al ejecutarse en CPU con PyTorch 2.5.1+cpu, puede utilizarse en entornos sin GPU para experimentos exploratorios.
- Prototipado de sistemas TTS completos: combinado con un fonemizador externo y un vocoder (no incluidos), podría integrarse en una cadena TTS para francés, siempre como punto de partida experimental, nunca en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el entrenamiento y la inferencia del piloto están pensados para CPU con PyTorch 2.5.1+cpu. No se especifica VRAM para GPU, dado que el modelo es de tamaño no disponible y el flujo documentado es CPU.
- GPU recomendadas: no disponible; el autor no documenta ejecución en GPU.
- Compatibilidad con GPU de consumo: probable dado el tamaño reducido (2 bloques Transformer por pila, anchura 128), pero no está verificado ni documentado.
- Opciones de despliegue: ejecución directa con scripts Bash (`run_cpu.sh`) en Linux x86-64; no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el protocolo indica un máximo de 15 minutos para preparación y 100 pasos de entrenamiento, pero no proporciona cifras de inferencia.

## Comparativa con modelos similares

No disponible. La information proporcionada no incluye modelos comparables en la misma categoría (modelos acústicos TTS en francés sobre SynPaFlex).

## Limitaciones y advertencias

- El modelo solo predice el espectrograma Mel; no incluye fonemización ni vocoder, por lo que no se puede usar directamente para generar audio inteligible sin piezas adicionales.
- Se entrena con solo 24 extractos y se valida con 8; los extractos de un mismo capítulo están correlacionados, por lo que la generalización no está demostrada.
- Las duraciones reales se proporcionan en validación, lo que impide evaluar la capacidad del modelo de predecir duraciones en condiciones reales.
- No mide inteligibilidad sobre texto libre ni el control de emociones.
- No se incluyen grabaciones del corpus; el repositorio solo contiene código y un protocolo de reproducción.
- El corpus fuente SynPaFlex tiene licencia CC BY-NC-SA 2.0 (uso no comercial, atribución, compartir igual); el modelo derivado no documenta su propia licencia, por lo que su uso comercial no está permitido con claridad.
- El extractor descarga el ZIP público mediante lectura de rangos HTTP; si el tamaño o formato del archivo cambia, los offsets deben verificarse antes de relanzar.
- Los directorios de salida deben estar vacíos; la reproducción con 100 pasos comparte un presupuesto de 15 minutos con margen de seguridad.
- No hay información sobre sesgos, alucinación u otras limitaciones más allá de las documentadas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simonlesaumon/Eloquence-TTS-SynPaFlex-pilot
- Publicación SynPaFlex (LREC 2018): https://aclanthology.org/L18-1677/
- Dataset SynPaFlex en Hugging Face: https://huggingface.co/datasets/datasets-CNRS/synpaflex-corpus
- Notice ORTOLANG: https://www.ortolang.fr/market/corpora/synpaflex-corpus
- Licencia del corpus (CC BY-NC-SA 2.0): https://creativecommons.org/licenses/by-nc-sa/2.0/
