# phgrouptechs/Denglish-VIESI-DE-GGUF

## Resumen

Denglish VIESI DE es un checkpoint experimental de un modelo de lenguaje entrenado desde cero con el framework VIESI 0.3.7, con 138.853.104 parametros. Lo publica el usuario phgrouptechs en Hugging Face y esta orientado a tareas de correccion y evaluacion de aleman, con un corpus bilingue aleman-vietnamita de 14.646.756 tokens. El propio autor advierte que el modelo fallo las cuatro comprobaciones iniciales de generacion (correccion en aleman, generacion de ejercicios A1 y evaluacion B2/C2), por lo que debe considerarse estrictamente material de investigacion.

El modelo se distribuye en formato GGUF en precision F32 (1,1 GB de repositorio) con el tokenizer, la configuracion y el manifiesto de entrenamiento incrustados, y requiere el lector VIESI incluido en el repositorio. No hay soporte declarado para llama.cpp ni Ollama. Su relevancia es limitada: sirve como ejemplo documentado de un pipeline de entrenamiento completo (pretraining + SFT) y de empaquetado GGUF para un runtime propio, no como modelo utilizable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo transformer entrenado desde cero con VIESI 0.3.7; no se detalla en la model card) |
| Parametros totales | 138.853.104 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (contexto de entrenamiento SFT) |
| Tipos de cuantizacion | F32 (GGUF); no se publican otras cuantizaciones |
| Idiomas soportados | Aleman (de) y vietnamita (vi) |
| Licencia | No disponible |
| Formato de pesos | GGUF (F32) y PyTorch (`viesi_weights.pt`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna mas alla de indicar que el modelo se entreno desde cero con VIESI 0.3.7 y que contiene 188 tensores. El entrenamiento consta de dos fases: un pretraining de 1.000 pasos sobre un corpus aleman-vietnamita de 14.646.756 tokens (mejor paso 900, eval loss 15,4995) y un SFT de 300 pasos con batch 8 y contexto de 512 tokens (mejor paso 200, eval loss 16,1329). El dataset incluye ejemplos sinteticos.

Los valores de eval loss (en torno a 15-16) son muy altos para un modelo de este tamano, lo que es coherente con el aviso del autor de que fallo las cuatro comprobaciones de generacion. El empaquetado GGUF embebe tokenizer, configuracion y manifiesto de entrenamiento, y los 188 tensores se verificaron contra el checkpoint SFT con un forward pass en CPU exitoso. No se menciona RLHF, DPO ni ninguna innovacion tecnica adicional.

## Capacidades

- Generacion de texto basica en aleman y vietnamita, aunque con calidad muy limitada segun el propio autor.
- Tareas previstas: correccion de texto en aleman, generacion de ejercicios de nivel A1 y evaluacion de nivel B2/C2.
- Resultado real segun la model card: decodificacion greedy produce un punto o texto vacio en las cuatro comprobaciones iniciales.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo aleman y vietnamita.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Investigacion sobre pipelines de entrenamiento desde cero: el repositorio documenta el flujo completo (pretraining, SFT, empaquetado GGUF, verificacion de tensores) y sirve como referencia reproducible para quien quiera replicar el proceso con VIESI.
- Estudio de fallos de generacion en modelos pequenos: el autor documenta explicitamente el fallo en las cuatro comprobaciones, lo que lo convierte en un caso de analisis de colapso en decodificacion greedy con eval loss elevado.
- Pruebas de integracion del runtime VIESI: el GGUF incluye tokenizer, configuracion y manifiesto, y se puede validar con el script `viesi_gguf.py` y el comando de comprobacion incluido en la model card.
- Verificacion de compatibilidad de formato GGUF con lectores propios: util para desarrolladores que implementen o depuren un lector GGUF distinto de llama.cpp.
- Docencia sobre evaluacion de modelos: el caso ilustra por que un eval loss alto y unas comprobaciones de generacion fallidas invalidan un checkpoint para tareas de tutoria o evaluacion de estudiantes.
- Banco de pruebas de seguridad en despliegues: sirve para comprobar que los filtros y avisos de un sistema detectan correctamente modelos marcados como "research only" y no los exponen a usuarios finales.

En ningun caso debe usarse para tutoria de aleman ni para evaluacion de estudiantes, tal como advierte el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion reportada son las cuatro comprobaciones iniciales de generacion (correccion en aleman, generacion de ejercicios A1, evaluacion B2/C2), todas fallidas, con ocho batches muestreados por comprobacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,55 GB en F32 para los 138,8 M de parametros, mas overhead del runtime; el repositorio completo ocupa 1,1 GB.
- GPU recomendadas: no se especifican; el autor solo documenta un forward pass en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU, dado el tamano.
- Opciones de despliegue: exclusivamente el lector VIESI incluido (`viesi_gguf.py`) con Python 3.12, PyTorch, `viesi==0.3.7`, `gguf==0.19.0` y `tokenizers==0.22.2`. No hay soporte declarado para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no incluye comparaciones con otros modelos y no se dispone de datos de rendimiento que permitan una comparativa rigurosa con alternativas de tamano similar.

## Limitaciones y advertencias

- El autor indica explicitamente "Research only" y que el modelo fallo las cuatro comprobaciones iniciales de generacion; no debe usarse para tutoria ni evaluacion de estudiantes.
- Riesgo de alucinacion y de salidas degeneradas: la decodificacion greedy produce un punto o texto vacio en las tareas previstas.
- Eval loss muy elevado (15,4995 en pretraining y 16,1329 en SFT), indicativo de un entrenamiento insuficiente o de un problema en el pipeline.
- Contexto limitado a 512 tokens.
- Solo aleman y vietnamita; sin capacidades de codigo, matematicas, vision ni tool calling documentadas.
- Licencia no disponible: no se puede asumir uso comercial permitido.
- El dataset incluye ejemplos sinteticos, con los sesgos y artefactos que ello conlleva.
- Dependencia de un runtime propio (VIESI 0.3.7) y de versiones concretas de librerias; no es compatible con el ecosistema llama.cpp/Ollama.
- No se incluyen optimizer checkpoint, corpus crudo, logs de entrenamiento ni ejemplos.

## Enlaces

- Hugging Face: https://huggingface.co/phgrouptechs/Denglish-VIESI-DE-GGUF
- Instrucciones de entrenamiento, fuentes de datos y limitaciones: https://github.com/hoang0650/denglish/blob/9ed59d4/README_TRAINING.md
