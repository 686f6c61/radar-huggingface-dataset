# ScAGI/Rattle-WikiText2-Byte-Transformer

## Resumen

Rattle WikiText-2 Byte Transformer es una línea base de investigación deliberadamente minúscula: un transformer decoder-only de 2.232 parámetros entrenado sobre bytes crudos de WikiText-2 en inglés. Lo desarrolla ScAGI y su propósito no es conversacional ni de uso general, sino servir como referencia reproducible y de bajo coste para estudiar el comportamiento de modelos byte-level en un corpus estándar.

El checkpoint ocupa 17.896 bytes en el formato nativo RATTF002, que no es compatible con Transformers, GGUF ni safetensors. El entrenamiento cubrió 16.384 pasos con 131.072 objetivos de byte muestreados y una ventana de contexto de solo 8 bytes, lo que lo sitúa muy lejos de los modelos de lenguaje convencionales en capacidad y aplicabilidad.

Su relevancia es metodológica: permite validar pipelines de entrenamiento, medir bits por byte y reproducir experimentos con un coste computacional despreciable, dentro de un ecosistema de herramientas propio (Rattle training lab).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only a nivel de byte |
| Parametros totales | 2.232 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8 bytes |
| Tipos de cuantizacion | No disponible (formato nativo RATTF002; no soporta cuantizacion estándar) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | RATTF002 (nativo, 17.896 bytes); no es Transformers, GGUF ni safetensors |

## Arquitectura y entrenamiento

Se trata de un transformer decoder-only que opera directamente sobre bytes en lugar de tokens subword. El modelo tiene 2.232 parámetros y una ventana de contexto de 8 bytes, lo que implica que solo puede condicionar la predicción del siguiente byte en función de los 8 bytes inmediatamente anteriores.

El entrenamiento se realizó durante 16.384 pasos, muestreando 131.072 objetivos de byte del conjunto WikiText-2 (Salesforce/wikitext). No se indica el uso de RLHF, DPO ni técnicas de alineación; tampoco se detalla la composición exacta del dataset más allá de la fuente WikiText-2. La evaluación reportada es de 3,934 bits por byte sobre 1.024 posiciones de byte reservadas del flujo de validación, una métrica parcial que el propio autor advierte que no constituye una puntuación completa del benchmark WikiText. El repositorio incluye el hash SHA-256 del checkpoint y enlaza al script de construcción y a los registros de ejecución en el Rattle training lab.

## Capacidades

- Predicción del siguiente byte sobre texto en inglés en ventanas de 8 bytes.
- Modelado de lenguaje a nivel de byte (byte-level language modeling) como tarea de investigación.
- Evaluación de métricas de bits por byte sobre WikiText-2.
- Reproducción de experimentos de entrenamiento con coste computacional mínimo.
- No es un chatbot ni un modelo de lenguaje general; no tiene capacidades de razonamiento, código, matemáticas, visión ni audio.
- No dispone de soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Validación de pipelines de entrenamiento: sirve para comprobar que un framework propio (como el Rattle training lab) entrena, guarda y carga correctamente un transformer decoder-only antes de escalar a modelos mayores.
- Reproducción de experimentos académicos: permite replicar el flujo completo de entrenamiento sobre WikiText-2 con un coste de cómputo despreciable y verificar la métrica de bits por byte reportada.
- Estudio de modelos byte-level: útil para analizar cómo se comporta un transformer cuando el vocabulario son los 256 valores de byte y el contexto es extremadamente corto.
- Pruebas de formato de checkpoint: el formato nativo RATTF002 y su hash SHA-256 permiten validar herramientas de serialización y verificación de integridad de pesos.
- Docencia y formación: ejemplo mínimo y ejecutable de un transformer decoder-only para explicar arquitectura, bucle de entrenamiento y evaluación sin requerir GPU.
- Benchmark de referencia para comparativas internas: línea base de 2.232 parámetros y 3,934 bits por byte contra la que medir mejoras de arquitectura o de datos en experimentos controlados.
- Pruebas de infraestructura de inferencia: al no requerir aceleración hardware, sirve para validar scripts de carga y ejecución en entornos sin GPU.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Bits por byte (validacion) | 3,934 | Sobre 1.024 posiciones de byte reservadas del flujo de validación; no es una puntuación completa de WikiText |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB; el checkpoint ocupa 17.896 bytes y el modelo tiene 2.232 parámetros, por lo que cabe en CPU sin problema.
- GPU recomendadas: no se requiere GPU; cualquier CPU es suficiente.
- Cabe en cualquier GPU consumer (y en cualquier dispositivo con unos pocos kilobytes de memoria), aunque no es necesario.
- Opciones de despliegue: no disponible para vLLM, llama.cpp, Ollama o TGI, ya que el formato RATTF002 no es compatible con estos motores. El despliegue requiere el código nativo del Rattle training lab.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de tamaño y propósito equivalentes (transformer byte-level de ~2.000 parámetros entrenado sobre WikiText-2).

## Limitaciones y advertencias

- Contexto de solo 8 bytes: el modelo no puede capturar dependencias más allá de 8 bytes, lo que limita severamente cualquier tarea de generación de texto coherente.
- No es un chatbot ni un modelo de lenguaje general; no debe emplearse en aplicaciones de producción conversacionales.
- Evaluación parcial: la métrica de 3,934 bits por byte se calcula sobre 1.024 posiciones de byte y no constituye una puntuación completa del benchmark WikiText.
- Solo inglés y solo a nivel de byte; sin capacidades multilingües ni de razonamiento.
- Licencia CC BY-SA 4.0: permite uso comercial, pero impone atribución y compartir-al-igual (share-alike) sobre obras derivadas; conviene revisar las obligaciones antes de redistribuir.
- Formato de pesos propietario (RATTF002): no es compatible con el ecosistema estándar (Transformers, GGUF, safetensors), lo que dificulta su integración en herramientas convencionales.
- Riesgo de alucinación: no aplica en el sentido habitual, pero el modelo no genera texto fiable más allá de predicciones de byte local.
- El repositorio no incluye el corpus fuente; los datos de WikiText-2 están sujetos a su propia atribución (CC BY-SA).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ScAGI/Rattle-WikiText2-Byte-Transformer
- Rattle training lab (script de construcción y registros): https://github.com/Marxist-Leninist/rattle-training-lab/tree/2d7dba09835115667c423ec29ed019dd7822ae23/native
- Dataset WikiText (Salesforce/wikitext): https://huggingface.co/datasets/Salesforce/wikitext
- Paper original de WikiText: https://arxiv.org/abs/1609.07843
