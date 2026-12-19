# phgrouptechs/Denglish-VIESI-DE-GGUF

## Resumen

Denglish VIESI DE es un checkpoint experimental de un modelo de lenguaje entrenado desde cero con el framework VIESI 0.3.7, publicado por phgrouptechs. Cuenta con 138.853.104 parametros y esta orientado a tareas de correccion y evaluacion de aleman en el contexto de estudiantes vietnamitas, segun se deduce del corpus bilingue aleman-vietnamita empleado. El modelo se distribuye en formato GGUF F32 y en pesos nativos PyTorch, e incluye el tokenizador, la configuracion y el manifiesto de entrenamiento.

El propio autor lo marca explicitamente como "research only" y advierte de que la decodificacion greedy produce un punto o texto vacio en tareas de correccion de aleman, generacion de ejercicios A1 y evaluacion B2/C2, por lo que no debe usarse para tutoria ni evaluacion de estudiantes. Se trata, por tanto, de un artefacto de investigacion con fines de reproducibilidad, no de un modelo listo para produccion.

Su relevancia es limitada: no hay soporte declarado para llama.cpp ni Ollama, requiere un lector VIESI especifico y la licencia no esta disponible. Resulta util unicamente como referencia de experimentacion con el framework VIESI y para estudiar el comportamiento de modelos pequenos entrenados en corpus reducidos y sinteticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (entrenado con VIESI 0.3.7) |
| Parametros totales | 138.853.104 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 512 tokens (contexto de entrenamiento SFT) |
| Tipos de cuantizacion | F32 (GGUF); pesos nativos PyTorch |
| Idiomas soportados | aleman (de), vietnamita (vi) |
| Licencia | no disponible |
| Formato de pesos | GGUF (F32) y PyTorch (`viesi_weights.pt`) |

## Arquitectura y entrenamiento

El modelo se entreno desde cero con VIESI 0.3.7 y 138.853.104 parametros. La arquitectura concreta no se detalla en la informacion disponible; el repo incluye 188 tensores verificados frente al checkpoint SFT y una pasada forward en CPU que se completo correctamente. El corpus de entrenamiento es aleman-vietnamita con 14.646.756 tokens e incluye ejemplos sinteticos.

El pretraining duro 1.000 pasos, con mejor paso en 900 y eval loss de 15,4995. El SFT duro 300 pasos, con mejor paso en 200 y eval loss de 16,1329, batch de 8 y contexto de 512. La evaluacion empleo ocho batches muestreados por comprobacion. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto en aleman y vietnamita, con corpus de entrenamiento de 14,6 millones de tokens.
- Tareas previstas: correccion de aleman, generacion de ejercicios de nivel A1 y evaluacion de nivel B2/C2.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a aleman y vietnamita.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Advertencia: la decodificacion greedy falla en las tareas previstas segun el propio autor.

## Casos de uso

- Reproducibilidad de investigacion: el repo incluye el manifiesto de entrenamiento, el tokenizador y la configuracion, lo que permite reproducir el experimento con VIESI 0.3.7 y verificar los 188 tensores frente al checkpoint SFT.
- Estudio del framework VIESI: sirve como ejemplo minimo de un checkpoint entrenado con VIESI 0.3.7, con pasos de pretraining y SFT documentados y eval loss registrada.
- Analisis de modelos pequenos en corpus reducidos: con 138,8 millones de parametros y 14,6 millones de tokens, es un caso de estudio sobre sobreajuste y calidad en regimen de datos escasos.
- Pruebas de lectura GGUF con el lector VIESI: permite validar el flujo `viesi_gguf.py --check` y la carga de pesos F32 en CPU con PyTorch 3.12.
- Evaluacion de corpus sinteticos: el autor indica que el dataset contiene ejemplos sinteticos, por lo que el modelo puede usarse para estudiar el efecto de datos sinteticos en tareas de correccion linguistica.
- Comparacion de formatos de pesos: al ofrecer GGUF F32 y checkpoint PyTorch con `SHA256SUMS`, permite contrastar integridad y comportamiento entre ambos formatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta eval loss: 15,4995 en pretraining (mejor paso 900) y 16,1329 en SFT (mejor paso 200), con ocho batches muestreados por comprobacion. No hay datos de MMLU, HumanEval, GSM8K ni metricas equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: con 138.853.104 parametros en F32, el peso ronda los 555 MB; el repo completo ocupa 2,2 GB.
- GPU recomendadas: no disponible; el autor solo documenta una pasada forward en CPU.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM, aunque no esta verificado por el autor.
- Opciones de despliegue: lector VIESI incluido (`viesi_gguf.py`) con `viesi==0.3.7`, `gguf==0.19.0` y `tokenizers==0.22.2` sobre Python 3.12 y PyTorch. No hay soporte declarado para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (modelos pequenos bilingues aleman-vietnamita entrenados con VIESI). Como referencia de orden de magnitud, un modelo de 138,8 millones de parametros se situa por debajo de modelos como GPT-2 small (124M) o Pythia-160M, pero no hay datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Uso restringido a investigacion: el autor indica explicitamente "Research only" y prohibe su uso para tutoria o evaluacion de estudiantes.
- Fallo en decodificacion greedy: produce un punto o texto vacio en correccion de aleman, generacion de ejercicios A1 y evaluacion B2/C2.
- Eval loss alta (15,4995 en pretraining y 16,1329 en SFT), lo que sugiere un modelo poco convergido.
- Contexto muy limitado: 512 tokens, insuficiente para conversaciones multi-turno o documentos largos.
- Datos sinteticos en el corpus, con el riesgo de sesgos y artefactos que ello conlleva.
- Licencia no disponible: no puede asumirse uso comercial.
- Sin soporte para llama.cpp ni Ollama; requiere el lector VIESI especifico.
- No se incluyen corpus crudo, logs de entrenamiento ni ejemplos; solo pesos, tokenizador, configuracion y manifiesto.
- Sesgos conocidos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/phgrouptechs/Denglish-VIESI-DE-GGUF
- Instrucciones de entrenamiento, fuentes de datos y limitaciones: https://github.com/hoang0650/denglish/blob/9ed59d4/README_TRAINING.md
