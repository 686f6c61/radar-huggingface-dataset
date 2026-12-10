# solintellegence/sol-lassi

## Resumen

Sol Lassi 600K es un modelo de lenguaje causal decoder-only de escala minima (600.000 parametros) publicado por solintellegence. No es un modelo pensado para uso productivo, sino un banco de pruebas para un optimizador propio denominado M-SimOW, entrenado desde cero con MLX sobre Apple Silicon. El checkpoint acumula 1.000 millones de exposiciones a tokens sobre un flujo equilibrado de FinePhrase, con un contexto de entrenamiento de solo 128 tokens.

La arquitectura es un transformer convencional de 6 bloques independientes, anchura oculta 96, atencion con 3 cabezas de dimension 32 y FFN con activacion gated SiLU de anchura 104. El tokenizador es un BPE a nivel de byte con 2.048 entradas y los embeddings de token estan atados a la cabeza de salida. Los pesos se distribuyen en formato MLX NPZ, lo que limita el consumo a entornos Apple Silicon.

Su relevancia es metodologica, no comparativa: documenta un experimento de entrenamiento reproducible (semilla 7, batch 32, secuencias de 128 tokens, dos fases de learning rate) y sirve para estudiar el comportamiento de M-SimOW en regimen de bajo parametro. El autor declara explicitamente que no hay resultados de Open SLM, ArithMark ni Intelligence Index para este checkpoint, y que las perdidas registradas provienen de minibatches de entrenamiento, no de evaluacion en held-out.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal, 6 bloques independientes |
| Parametros totales | 600.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en MLX NPZ sin variantes publicadas) |
| Idiomas soportados | en |
| Licencia | CC BY 4.0 |
| Formato de pesos | MLX NPZ (`model.npz`) |

Parametros adicionales de arquitectura: anchura oculta 96, atencion con 3 cabezas de dimension 32, FFN gated SiLU con anchura 104, tokenizador BPE byte-level de 2.048 entradas, embeddings atados a la cabeza de salida.

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico de transformer decoder-only con atencion causal, organizado en 6 bloques independientes de anchura 96. La FFN usa activacion gated SiLU con anchura 104, ligeramente superior a la oculta, y la atencion se reparte en 3 cabezas de 32 dimensiones. Los embeddings de entrada estan atados a la proyeccion de salida, practica habitual para reducir parametros en modelos de escala reducida. No hay innovaciones de atencion (no es linear attention, no es MoE, no es hibrido SSM).

El entrenamiento se ejecuto con MLX sobre Apple Silicon, con secuencias de 128 tokens, batch de 32 y semilla 7, acumulando 1.000 millones de exposiciones a tokens. Los datos provienen de las configuraciones `faq`, `math`, `table` y `tutorial` de FinePhrase, concretamente del flujo `FinePhrase-balanced-500m-2k-v2` (500 millones de tokens de stream, reutilizados hasta alcanzar los 1.000 millones de exposiciones). El optimizador M-SimOW uso momentum beta 0,8 y weight decay desacoplado de 0,1, con learning rate de 0,006 durante las primeras 500 millones de exposiciones y 0,003 en las 500 millones restantes. No se documenta RLHF, DPO ni ninguna fase de alineacion posterior.

## Capacidades

- Generacion de texto autoregresiva basica en ingles, limitada a continuaciones cortas por su contexto de 128 tokens.
- Modelo base sin instruction tuning: no sigue instrucciones ni mantiene formato conversacional.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- Multilingue limitado: el autor solo declara ingles y el vocabulario BPE de 2.048 entradas no cubre idiomas diversos.
- Sin vision, audio, thinking mode ni ninguna modalidad adicional.
- Utilidad real como sujeto de experimentos de optimizacion, no como generador de contenido fiable.

## Casos de uso

- Investigacion de optimizadores: reproducir el run de M-SimOW con la semilla, batch y learning rates documentados para comparar curvas de perdida frente a AdamW u otros optimizadores en regimen de bajo parametro.
- Validacion de pipelines MLX: usar el modelo como smoke test de carga, tokenizacion y generacion en entornos Apple Silicon antes de desplegar modelos mayores con la misma libreria.
- Docencia de arquitecturas transformer: sus 600.000 parametros y 6 bloques permiten inspeccionar pesos, formas y flujo de activaciones en un portatil sin GPU dedicada.
- Pruebas de tokenizadores BPE byte-level: el vocabulario de 2.048 entradas sirve para estudiar el impacto del tamano de vocabulario en modelos pequenos sobre dominios concretos (FAQ, matematicas, tablas, tutoriales).
- Experimentos de curricula de datos: el uso de cuatro configuraciones de FinePhrase permite analizar como afecta la mezcla de dominios a un modelo con contexto de 128 tokens.
- Benchmarking de infraestructura de entrenamiento: medir throughput y consumo energetico de MLX en Apple Silicon con un modelo que entrena en minutos, como referencia antes de escalar.
- Generacion de texto controlada en entornos de prueba: producir continuaciones cortas para validar sistemas de deteccion de repeticion o de filtrado de salidas degeneradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no existen resultados de Open SLM, ArithMark ni Intelligence Index para este checkpoint, y que las perdidas registradas corresponden a minibatches de entrenamiento y no miden rendimiento en held-out.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB para los pesos en precision nativa (600.000 parametros en MLX NPZ); el consumo real lo domina el runtime de MLX y el tokenizador.
- GPU recomendadas: no aplica en el sentido habitual; el modelo esta diseñado para Apple Silicon (serie M) mediante MLX.
- Cabe en cualquier consumer GPU y en CPU, pero la ruta de ejecucion documentada (`modeling_sol_lassi.py` y `keystone_mlx/`) depende de MLX, por lo que en hardware no Apple requiere adaptacion.
- Opciones de despliegue: carga mediante `snapshot_download` de huggingface_hub y el loader propio del repositorio; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Por escala, la generacion de 48 tokens deberia completarse en decimas de segundo en Apple Silicon, pero no hay cifras publicadas.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de 600.000 parametros con licencia CC BY 4.0 y runtime MLX que permitan una comparacion rigurosa de parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Modelo base sin instruction tuning: no responde a instrucciones y no debe usarse en aplicaciones conversacionales.
- Calidad de generacion muy limitada: el autor advierte de repeticiones, perdida de coherencia y afirmaciones incorrectas.
- Contexto de solo 128 tokens, insuficiente para practicamente cualquier tarea de documento o dialogo multi-turno.
- Entrenamiento unicamente en ingles; el vocabulario de 2.048 entradas penaliza cualquier otro idioma.
- Sesgos desconocidos: no se documenta analisis de sesgos ni composicion detallada del dataset mas alla de las cuatro configuraciones de FinePhrase.
- Riesgo alto de alucinacion por escala y por ausencia de alineacion.
- Licencia CC BY 4.0 permite uso comercial con atribucion, pero FinePhrase y sus datasets de origen mantienen sus propios terminos, que deben respetarse.
- Dependencia de MLX y de `keystone_mlx/`: la portabilidad a otros runtimes no esta garantizada ni documentada.
- Sin evaluacion en held-out: no hay evidencia publicada de generalizacion, por lo que cualquier uso fuera de investigacion carece de base empirica.

## Enlaces

- Hugging Face: https://huggingface.co/solintellegence/sol-lassi
- Repositorio del modelo (pesos, loader y tokenizador): https://huggingface.co/solintellegence/sol-lassi/tree/main
- Licencia CC BY 4.0: https://huggingface.co/solintellegence/sol-lassi/blob/main/LICENSE
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados a este modelo.
