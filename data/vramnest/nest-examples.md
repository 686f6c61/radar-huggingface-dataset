# vramnest/nest-examples

## Resumen

Nest examples es un repositorio de demostración publicado por vramnest que contiene dos pequeños ajustes finos (fine-tunes) del modelo base Nest, entrenados con la herramienta de línea de comandos de Vramnest. El objetivo declarado por el autor no es ofrecer un modelo útil en producción, sino ilustrar dos propiedades del ecosistema: la reproducibilidad byte a byte del entrenamiento y la exportación a GGUF, y el significado de un registro de modelo en la cadena Robinhood Chain con su tarjeta de entrenamiento.

Los dos artefactos incluidos, `nest-recipes-q8.gguf` y `nest-lighthouse-q8.gguf`, se han entrenado respectivamente sobre `data/recipes.txt` y `data/lighthouse.txt`, con adaptadores LoRA en formato PEFT fusionados en los pesos finales. El modelo base Nest tiene 2,7 millones de pesos, una escala muy reducida que lo sitúa en la categoría de juguete experimental y no de asistente de propósito general.

La relevancia de este repositorio es metodológica: sirve como referencia verificable para desarrolladores interesados en pipelines de entrenamiento deterministas, exportación a GGUF y trazabilidad de artefactos mediante huellas SHA-256 y registros on-chain. No aporta capacidades nuevas de modelado ni resultados de evaluación competitivos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (según modelo base Nest; detalles de capas no disponibles) |
| Parámetros totales | 2,7 millones de pesos en el modelo base Nest (recuento proporcionado por el autor) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el entrenamiento usó `--seq 64` como longitud de secuencia |
| Tipos de cuantización | q8 (única cuantización publicada, según el nombre de los ficheros y el flag `--weights q8`) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (artefactos finales) y safetensors/PEFT para los adaptadores LoRA en `adapter-*/` |

## Arquitectura y entrenamiento

Nest examples parte del modelo base Nest (`vramnest/nest`), al que se aplican dos procesos de ajuste fino mediante LoRA con rango 16, sobre un único texto de entrenamiento en cada caso (`data/recipes.txt` y `data/lighthouse.txt`). El comando documentado fija 120 pasos, secuencia de 64 tokens, tamaño de batch 4 y semilla 1, lo que según el autor reproduce los ficheros GGUF byte a byte en cualquier máquina e independientemente del número de hilos, verificado en integración continua sobre Linux y Windows.

El pipeline es: entrenamiento con `vramnest train`, exportación a GGUF con `vramnest export --weights q8`, generación de huella con `vramnest fingerprint` y verificación con `vramnest verify`. Cada archivo `.gguf` se acompaña de una tarjeta de entrenamiento (`.card.json`) con el base, el SHA-256 del texto de entrenamiento, la configuración y las pérdidas en hold-out, además del adaptador LoRA en PEFT y el texto original. Los registros on-chain en Robinhood Chain vinculan cada fichero con su transacción de Blockscout.

## Capacidades

- Generación de texto autoregresiva en inglés.
- Reproducción de estilo superficial de la página empleada en el entrenamiento (recetas o textos sobre faros).
- Exportación a GGUF e integración con llama.cpp (`llama-completion`) y Ollama mediante `Modelfile`.
- Trazabilidad mediante SHA-256 y registro en cadena.
- Reproducibilidad determinista del entrenamiento y de la exportación.
- No dispone de soporte verificado de tool calling, agentes, razonamiento multi-paso, capacidades multilingües, visión ni audio.

## Casos de uso

- Verificación de pipelines CI/CD reproducibles: los ficheros sirven como referencia para comprobar que una build de entrenamiento y exportación produce el mismo hash binario en Linux y Windows, integrándose en tests de integración.
- Auditoría de procedencia de modelos: el par fichero `.gguf` más tarjeta `.card.json` más transacción on-chain permite demostrar qué datos y configuración generaron un artefacto, útil en entornos con requisitos de trazabilidad.
- Demostración de ajuste fino con LoRA de bajo coste: ejemplo mínimo para enseñar el flujo `train`, `export`, `fingerprint`, `verify` con 120 pasos y rangos bajos, replicable en portátil.
- Prueba de integración con llama.cpp y Ollama: los ficheros pequeños son adecuados para validar que un pipeline de despliegue local carga GGUF correctamente antes de subir de tamaño.
- Material docente sobre cuantización q8 y fusión de adaptadores PEFT en GGUF: sirve para explicar el efecto de la cuantización en un modelo de 2,7 M de pesos.
- Benchmark de herramientas de registro de modelos: uso de los registros de Robinhood Chain y Blockscout para probar sistemas de catálogo de artefactos ligados a blockchain.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que los modelos "repiten lo aprendido" y son una demostración, no generadores útiles, sin cifras de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida por el tamaño (2,7 M de pesos en q8, del orden de megabytes); no se proporcionan cifras exactas.
- GPU recomendadas: no disponible; cabe en CPU y en cualquier GPU consumer por tamaño.
- Compatibilidad con GPU consumer: sí, previsiblemente en cualquier tarjeta actual, dado el tamaño del modelo.
- Opciones de despliegue: llama.cpp (`llama-completion`), Ollama (`Modelfile` con `FROM ./nest-lighthouse-q8.gguf`, `ollama create` y `ollama run`), y la cadena de herramientas de Vramnest CLI.
- Latencia y throughput: no disponibles; con este tamaño se esperan tiempos de milisegundos por token en CPU, pero no hay medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Uso previsto | Disponibilidad |
|---|---|---|---|---|---|
| vramnest/nest-examples | 2,7 M (base Nest) | No disponible (seq 64 en entrenamiento) | MIT | Demostración de reproducibilidad y registro on-chain | Hugging Face |
| vramnest/nest | 2,7 M | No disponible | No disponible en la información | Modelo base del que derivan los ejemplos | Hugging Face |
| Modelos tipo GPT-2 small | 124 M | 1024 | MIT (según variantes) | Generación de texto en inglés, referencia de tamaño pequeño | Múltiples |
| SmolLM-135M | 135 M | 2048 (según versión) | Apache 2.0 (según variantes) | Modelo pequeño para pruebas locales y docencia | Hugging Face |

La comparación con alternativas más grandes solo es ilustrativa: Nest examples está dos órdenes de magnitud por debajo en parámetros, y no hay datos de rendimiento para contrastar.

## Limitaciones y advertencias

- Modelo de demostración: con 2,7 M de pesos y unos 740 tokens de entrenamiento por ejemplo, el autor advierte que repite y no escribe de forma útil.
- Sesgos: no documentados; el entrenamiento con textos muy cortos y temáticos puede sesgar hacia esos dominios.
- Alucinación: alta probabilidad de texto incoherente o repetitivo dado el tamaño y los datos.
- Limitaciones de contexto e idioma: entrenado solo en inglés, secuencia de 64 tokens, sin contexto extendido declarado.
- Licencia MIT: uso comercial permitido con atribución; conviene revisar la licencia del modelo base `vramnest/nest`, no detallada en la información.
- Caveats de producción: la dependencia de un registro on-chain en Robinhood Chain y de la CLI de Vramnest introduce dependencias externas; no usar como generador de contenido real.
- El repositorio ocupa 0.0 GB según la información del Hub, lo que refleja su escala mínima.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vramnest/nest-examples
- Modelo base Nest: https://huggingface.co/vramnest/nest
- Web de Vramnest: https://vramnest.fun
- Registro de modelos: https://vramnest.fun/registry/
- Registro on-chain de `nest-recipes-q8.gguf`: https://robinhoodchain.blockscout.com/tx/0xedf4a967852d292bddd84e6f6947679ae0ea309f4138c91806283228300e8039
- Registro on-chain de `nest-lighthouse-q8.gguf`: https://robinhoodchain.blockscout.com/tx/0x7798fed6ff01a475065dd1c71a9ce8a0564e521c1f29ab0883a156e1f201edd0
