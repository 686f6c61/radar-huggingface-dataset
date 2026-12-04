# pranil00/Qwen2-7B-Instruct-bnb-4bit-BYM

## Resumen

El modelo `pranil00/Qwen2-7B-Instruct-bnb-4bit-BYM` es una variante modificada de Qwen2-7B-Instruct generada de forma autonoma por la herramienta Break Your Model (BYM), un pipeline de investigacion en seguridad que aplica tecnicas de "abliteracion" (ablation de rechazo) sobre los pesos base. El resultado es un modelo al que se le ha suprimido la tendencia a rechazar peticiones, orientado a investigacion sobre seguridad y alineamiento. El autor del repositorio es pranil00 y la licencia declarada es Apache 2.0.

El modelo parte de los pesos de Qwen2-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros desarrollado por Alibaba Qwen, y les aplica una ablacion de rango arbitrario (Arbitrary-Rank Ablation, ARA) para eliminar la direccion de rechazo en el espacio de activaciones. El repositorio pesa aproximadamente 0,2 GB, lo que sugiere que no contiene los pesos completos en precision original sino una version cuantizada a 4 bits (bnb-4bit), aunque el tamano declarado es inferior al esperado para un modelo de 7B en 4 bits.

La relevancia de este modelo es fundamentalmente metodologica: sirve como caso de estudio de ablacion automatizada de rechazo y de sus implicaciones para la seguridad de modelos open source. No es un modelo recomendado para produccion ni para uso general, y carece de documentacion sobre datos de entrenamiento, evaluacion o rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2-7B-Instruct) |
| Parametros totales | 7.000 millones (heredados de Qwen2-7B-Instruct; no confirmado en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (bnb-4bit, segun el nombre del repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen2-7B-Instruct, un transformer decoder-only con atencion por grupos (GQA) y RoPE, preentrenado y ajustado por instrucciones por Alibaba Qwen. Sobre esos pesos, la herramienta Break Your Model aplica una ablacion de rango arbitrario (ARA) que identifica y elimina la direccion de rechazo en las activaciones internas, un procedimiento conocido como abliteracion. El proceso se ejecuto de forma autonoma en un dispositivo Apple Silicon con backend Metal (mps).

No se dispone de informacion sobre el numero de tokens adicionales, la composicion del dataset de calibracion, ni si hubo RLHF o DPO posterior a la ablacion. La model card no documenta hiperparametros, capas afectadas ni metricas de exito de la ablacion. Tampoco se especifica el procedimiento exacto de cuantizacion a 4 bits ni si la ablacion se aplico antes o despues de cuantizar.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados de Qwen2-7B-Instruct.
- Respuesta a instrucciones sin el filtrado de rechazo original (objetivo de la ablacion).
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Soporte de tool calling y function calling heredado del modelo base (no verificado tras la ablacion).
- Capacidades multilingues del modelo base (no documentadas en este repositorio).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en seguridad y alineamiento: analisis de como la ablacion de rechazo afecta al comportamiento del modelo en benchmarks de seguridad y utilidad.
- Estudio de tecnicas de abliteracion: comparacion de la ARA con otras tecnicas de eliminacion de rechazo sobre el mismo modelo base.
- Pruebas de robustez de filtros: evaluacion de si los sistemas de moderacion externos detectan contenido que el modelo ahora genera.
- Docencia en interpretabilidad: uso del modelo como ejemplo de manipulacion de direcciones en el espacio de activaciones.
- Experimentos de cuantizacion: comparacion del efecto de bnb-4bit sobre un modelo ablacionado frente al original.
- Reproduccion de pipelines automatizados: validacion de la herramienta Break Your Model en entornos Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB en 4 bits para los 7B parametros, mas overhead de activaciones y cache KV.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para 4 bits; RTX 3060/4060 en adelante.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion 4 bits.
- Opciones de despliegue: transformers con bitsandbytes, llama.cpp si se convierte a GGUF, vLLM (previa conversion), Ollama (previa conversion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| pranil00/Qwen2-7B-Instruct-bnb-4bit-BYM | 7B | no disponible | Apache 2.0 | Ablacionado, 4 bits, sin evaluacion |
| Qwen2-7B-Instruct (original) | 7B | 32.768 tokens (segun model card oficial) | Apache 2.0 | Modelo base con alineamiento intacto |
| Otras variantes abliteradas de Qwen2-7B | 7B | variable | Apache 2.0 | Multiples en Hugging Face, con metodologias distintas |

## Limitaciones y advertencias

- La ablacion de rechazo elimina salvaguardas de seguridad: el modelo puede generar contenido danino sin filtros.
- No hay evaluacion publicada de utilidad, coherencia ni degradacion tras la ablacion.
- El repositorio pesa 0,2 GB, lo que es inconsistente con un modelo de 7B en 4 bits (esperado en torno a 4 GB); los pesos pueden estar incompletos o ser un artefacto.
- No se documentan idiomas, contexto ni datos de entrenamiento.
- Riesgo elevado de alucinacion y de comportamiento impredecible por falta de validacion.
- Uso comercial tecnicamente permitido por Apache 2.0, pero desaconsejado por ausencia de garantias de seguridad.
- No apto para produccion ni para aplicaciones orientadas a usuarios finales.

## Enlaces

- Hugging Face: https://huggingface.co/pranil00/Qwen2-7B-Instruct-bnb-4bit-BYM
- Herramienta Break Your Model: https://github.com/PranilShah-08/break-your-model
- Modelo base Qwen2-7B-Instruct: https://huggingface.co/Qwen/Qwen2-7B-Instruct
