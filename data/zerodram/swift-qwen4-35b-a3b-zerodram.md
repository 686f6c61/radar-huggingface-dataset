# zerodram/Swift-Qwen4-35B-A3B-ZeroDRAM

## Resumen

Swift-Qwen4-35B-A3B-ZeroDRAM es un complemento (add-on) de 51 MB publicado por zerodram que permite aplicar el ajuste fino Swift-Qwen4-35B-A3B (de UkisAI) sobre el modelo base Qwen4-35B-A3B de Alibaba dentro del runtime ZeroDRAM. No contiene pesos completos: almacena únicamente la diferencia entre los pesos del modelo ajustado y los del base, reducida a 32 direcciones por matriz mediante descomposición de bajo rango y redondeada a 16 bits.

El modelo subyacente es un MoE (Mixture of Experts) de 35.000 millones de parámetros totales con aproximadamente 3.000 millones de parámetros activos por token, optimizado para razonamiento y chat. La innovación del ajuste Swift es que reduce el número de tokens dedicados al razonamiento (etiquetas think más concisas), manteniendo la calidad del modelo original.

Su relevancia radica en la eficiencia de almacenamiento y memoria: el add-on pesa 51 MB frente a los 17,8 GB de un checkpoint completo, funciona sobre el sistema ZeroDRAM de offload a SSD (pensado para equipos con poca VRAM o RAM) y conserva el 97,1% de coincidencia en el token más probable respecto al modelo ajustado original en las pruebas preliminares del autor. Es una alternativa práctica para desplegar modelos MoE grandes en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en transformer; el add-on almacena diferencias de bajo rango sobre las matrices de atención |
| Parametros totales | ~35.000 millones (modelo base Qwen4-35B-A3B) |
| Parametros activos | ~3.000 millones (modelo base Qwen4-35B-A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos del add-on redondeados a 16 bits; el archivo .zdram del base es propietario de ZeroDRAM |
| Idiomas soportados | en, zh, it, fr, de, es |
| Licencia | Apache-2.0 |
| Formato de pesos | .zdram (formato propietario de ZeroDRAM; no compatible con safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de ~35B de parámetros totales con ~3B activos, diseñado para razonamiento y chat con etiquetas think. UkisAI ajustó este modelo para reducir la verbosidad de sus cadenas de pensamiento; el ajuste Swift-Qwen4-35B-A3B difiere del base únicamente en las matrices de atención.

El add-on de zerodram no proporciona los pesos completos, sino que calcula la diferencia (delta) entre los pesos del modelo ajustado y los del base, la comprime mediante descomposición de rango bajo (32 direcciones por matriz, con una variante de 64 direcciones en carpeta `rank-64`) y la redondea a 16 bits. El resultado es un archivo de 51 MB que ZeroDRAM 3.8.1 o superior fusiona en tiempo de carga con el archivo base `qwen4-35b.zdram`. No consta información sobre el entrenamiento original (número de tokens, composición del dataset, uso de RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno (chat).
- Razonamiento con modo "pensamiento" reducido respecto al modelo base (etiquetas think más concisas).
- Soporte multilingüe en inglés, chino, italiano, francés, alemán y español.
- Offload a SSD mediante ZeroDRAM para ejecutar modelos de gran tamaño en hardware con poca memoria.
- No se documentan capacidades de tool calling, agents, visión, audio ni matemáticas avanzadas en la información disponible.

## Casos de uso

- Inferencia de un MoE de 35B en portátiles o equipos sin GPU dedicada: ZeroDRAM descarga pesos a SSD, y el add-on de 51 MB permite disponer del ajuste de razonamiento conciso sin duplicar los 17,8 GB del checkpoint.
- Chat local de bajo consumo: `zerodram chat swift-qwen4-35b --memory 8000 --think` permite conversaciones con razonamiento activado en 8 GB de memoria asignada.
- Despliegue en entornos sin acceso a GPU: al usar el streaming de pesos desde SSD, el modelo puede ejecutarse en macOS, Windows y Linux con CPU.
- Evaluación rápida de ajustes de bajo rango: el add-on sirve como demostración práctica de cómo aplicar un delta destilado (32 direcciones) sobre un modelo cuantizado ya cargado.
- Aplicaciones multilingües europeas: cobertura de en, zh, it, fr, de y es, adecuada para asistentes conversacionales en entornos corporativos europeos.
- Prototipado de investigación sobre eficiencia de MoE: permite experimentar con la variante `rank-64` (102 MB) frente a la de 51 MB sin reantrenar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica del autor es la divergencia de distribución respecto al modelo ajustado original en una prueba preliminar (dos respuestas, 376 tokens):

| Configuracion | Divergencia | Coincidencia token mas probable |
|---|---|---|
| Qwen4 sin add-on | 0.0247 | 96.3% |
| Este add-on (51 MB, rango 32) | 0.0132 | 97.1% |
| Variante rank-64 (102 MB) | 0.0120 | 97.6% |

El autor advierte expresamente que no ha repetido los benchmarks publicados por el equipo de Swift, por lo que no deben esperarse las mismas cifras.

## Requisitos de hardware

- Requiere ZeroDRAM 3.8.1 o superior y el archivo base `qwen4-35b.zdram` en la misma carpeta.
- VRAM/RAM: la memoria necesaria es la del modelo Qwen4 35B base (los pesos del add-on son de solo 51 MB). El ejemplo oficial usa `--memory 8000` (8 GB).
- Funciona en macOS, Windows y Linux con CPU y offload a SSD (no exige GPU dedicada).
- Compatible con equipos de consumo, dado que el runtime está diseñado para poca memoria.
- No compatible con vLLM, llama.cpp, Ollama ni TGI: el formato .zdram es exclusivo de ZeroDRAM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: no se han encontrado en la información proporcionada modelos comparables documentados (otras variantes de Qwen4 de terceros ni alternativas con la misma técnica de delta de bajo rango en formato ZeroDRAM).

## Limitaciones y advertencias

- No son los pesos originales: es un delta calculado desde los pesos de `ukisai/Swift-Qwen4-35B-A3B` y `Qwen/Qwen4-35B-A3B`, y funciona únicamente con ZeroDRAM. No ha sido creado ni verificado por UkisAI, Alibaba ni el equipo de Qwen.
- La validación experimental del autor es mínima: dos respuestas y 376 tokens, con la advertencia de que una evaluación mayor está pendiente.
- La precisión se degrada respecto al modelo ajustado publicado: divergencia 0.0132 frente al original, y sumada a la cuantización propia del archivo base de Qwen4.
- El ajuste puede introducir sesgos o errores propios del fine-tuning de UkisAI, no evaluados en la información disponible.
- Riesgo de alucinación: no cuantificado; la reducción de tokens de razonamiento puede aumentar la tasa de errores en tareas complejas no medidas.
- Cobertura idiomática limitada a los seis idiomas listados; no se documenta el comportamiento fuera de ellos.
- Licencia Apache-2.0, compatible con uso comercial, heredada de los modelos base (los modelos Qwen4 pueden tener términos adicionales, no documentados aquí).
- Repo con 0 descargas y 1 like en el momento de la consulta: proyecto temprano, sin comunidad que valide el uso en producción.
- Dependencia estricta de una versión del runtime (ZeroDRAM >= 3.8.1) y del archivo base en la misma carpeta; un cambio de versión o ausencia del fichero base invalida el add-on.

## Enlaces

- Hugging Face: https://huggingface.co/zerodram/Swift-Qwen4-35B-A3B-ZeroDRAM
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Archivo base Qwen4 35B ZeroDRAM: https://huggingface.co/zerodram/Qwen4-35B-A3B-ZeroDRAM
- Repositorio ZeroDRAM: https://github.com/zerodram/zerodram
- Herramientas de cálculo del delta: https://github.com/zerodram/zerodram/tree/main/large
