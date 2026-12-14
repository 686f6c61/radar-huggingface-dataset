# nicomanet/daisy-gemma4-e4b-sft-gguf

## Resumen

Daisy Gemma 4 E4B SFT es un ajuste fino (SFT) del modelo google/gemma-4-E4B-it, desarrollado por el usuario nicomanet y distribuido unicamente en formato GGUF. El modelo esta orientado a roleplay conversacional y se publica como artefacto de investigacion, no como producto listo para produccion. Forma parte de un estudio de roleplay de tres niveles (270M, E2B y E4B) en el que se comparan variantes ajustadas frente a los modelos originales de Google.

El dato mas relevante de esta ficha es que el propio autor documenta el ajuste como un resultado negativo: el modelo base original supero claramente al fine-tune en la evaluacion interna (media Sol de 67,22 para el modelo original frente a 58,21 para el ajustado, con una diferencia de -8,70 puntos emparejados sobre 23 pares). Ademas, el cumplimiento de respuestas de 40 a 100 palabras cayo de 80/120 a 25/120. El autor recomienda explicitamente usar el modelo original como referencia.

El repositorio contiene una unica cuantizacion Q4_K_M de 5.302.268.800 bytes, verificada con llama.cpp (commit 88405c1afe4557e6e90e078650d94d61a3a568aa, runtime b13171). Los pesos completos declarados en los metadatos del Hub suman 7.463.013.674 parametros y el tamano total del repositorio es de 5,3 GB. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de google/gemma-4-E4B-it; el autor no detalla la arquitectura interna) |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens (contexto usado en la verificacion con llama.cpp; no se declara el maximo del modelo base) |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto unicamente; no se incluye BF16 ni otro formato de respaldo) |

## Arquitectura y entrenamiento

No se detalla en la informacion disponible la arquitectura interna del modelo base google/gemma-4-E4B-it ni la composicion del dataset de ajuste fino. El autor indica que el checkpoint aprobado tiene SHA-256 `7006dd12b11a97f7d18cc35f7c9123a0ae849ab4505ec1003dfe41da2221b866` y que la conversion a GGUF se realizo con el conversor oficial de ggml-org/llama.cpp en el commit `88405c1afe4557e6e90e078650d94d61a3a568aa`, correspondiente al runtime b13171.

El proceso de cuantizacion empleo matrices de importancia (imatrix) ajustadas unicamente con texto de entrenamiento, sin usar el pack de desarrollo bloqueado. La verificacion de la cuantizacion se realizo sobre una porcion de validacion privada de cuatro fragmentos de 256 tokens: la perplejidad BF16 fue de 38,1075 y la de Q4_K_M de 37,7788, una variacion de -0,3287 (-0,86 % relativo). El autor advierte que esta perplejidad es un diagnostico direccional pequeno y no una puntuacion de roleplay sobre datos retenidos. No se incluyen dataset, trazas ni matrices en el repositorio.

La evaluacion completa se realizo sobre los pesos BF16 originales (no sobre el GGUF), con 24 briefs independientes, cinco beats bloqueados, contexto de 8.192 tokens, guarda de 1.024 tokens generados, temperatura 0,7, top-p 0,9, min-p 0,05, top-k desactivado y semilla base 0, con `enable_thinking=False` y EOT nativo 106.

## Capacidades

- Generacion de texto conversacional orientada a roleplay multi-turno.
- Conversacion con contexto de hasta 8.192 tokens en la configuracion verificada.
- Plantilla de chat compatible con llama.cpp mediante `--jinja` y con Ollama mediante Modelfile.
- Soporte de modo de razonamiento desactivable (`enable_thinking=False` en la plantilla de chat); el autor verifica que no se detecto fuga de etiquetas think ni de protocolo en las pruebas de humo.
- Finalizacion nativa con EOT ID 106 verificada en 8 de 8 turnos de prueba por GGUF.
- Capacidades multilingues: no disponibles.
- Tool calling, function calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre ajuste fino en roleplay: el artefacto sirve como brazo documentado de un estudio comparativo de tres niveles (270M, E2B, E4B) frente a los modelos originales, permitiendo inspeccionar mejoras y regresiones de forma reproducible.
- Reproduccion de resultados negativos: util para validar metodologias de evaluacion de SFT en dialogos de rol, dado que el autor publica el desglose completo de metricas mecanicas y de calidad.
- Pruebas de cuantizacion GGUF con imatrix: el repositorio documenta el proceso de conversion, los hashes y la verificacion de perplejidad, lo que lo hace util como referencia de pipeline de cuantizacion con llama.cpp b13171.
- Experimentos de control de longitud de respuesta: el modelo permite estudiar por que un fine-tune degrada el cumplimiento de rangos de palabras (de 80/120 a 25/120 en el rango 40-100 palabras) manteniendo la mediana en 35 palabras.
- Despliegue local en entornos de investigacion con llama.cpp u Ollama: el modelo cabe en 5,3 GB en Q4_K_M y puede ejecutarse con `llama-server` o `ollama run` para sesiones de prueba controladas.
- Analisis de coherencia de estado conversacional: adecuado para estudiar fallos de continuidad en roleplay (el autor reporta 19/24 flags de continuidad frente a 11/23 del modelo original, un dato que conviene interpretar con cautela por la diferencia de calidad global).

## Benchmarks y rendimiento

El autor publica una tabla comparativa de seis brazos sobre los pesos BF16 originales. Los datos mas relevantes para este modelo (Daisy-E4B) frente a su base (E4B Stock):

| Metrica | E4B Stock | Daisy-E4B |
|---|---|---|
| Bytes BF16 | 15.992.595.884 | 15.882.477.500 |
| Intercambios completos duros (Adaptive/Fixed) | 24/24 / 24/24 | 24/24 / 24/24 |
| Cortes (Adaptive/Fixed) | 0 / 0 | 0 / 0 |
| Respuestas vacias (Adaptive/Fixed) | 0 / 0 | 0 / 0 |
| Bucles de 4-gramas (Adaptive/Fixed) | 0 / 0 | 6 / 3 |
| Agencia mecanica (Adaptive/Fixed) | 6 / 13 | 10 / 8 |
| Cumplimiento 40-100 palabras (Adaptive/Fixed) | 80/120 / 78/120 | 25/120 / 29/120 |
| Mediana de palabras (Adaptive/Fixed) | 42,0 / 43,0 | 35,0 / 35,5 |
| Sol valido / elegible | 23/24 | 24/24 |
| Media Sol (validos) | 67,22 | 58,21 |
| Delta de calidad emparejado | referencia | -8,70 (23 pares) |
| Agencia Sol | 3/23 (13,0 %) | 3/24 (12,5 %) |
| Continuidad Sol | 11/23 (47,8 %) | 19/24 (79,2 %) |

Verificacion de cuantizacion Q4_K_M: perplejidad BF16 38,1075 frente a 37,7788 de la cuantizacion (-0,86 % relativo), con 8/8 turnos finalizados en EOT nativo 106 y sin fuga de etiquetas think, protocolo ni `unused49`. El autor subraya que estas son comprobaciones de sanidad y no nuevas puntuaciones Sol ni garantias sobre prompts arbitrarios.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,3 GB solo para los pesos en Q4_K_M, mas el espacio de contexto y el estado de la KV cache para 8.192 tokens (el autor no caracteriza el consumo de memoria).
- GPU recomendadas: el autor verifico la cuantizacion en una NVIDIA L4; no se declaran otras GPU probadas.
- Cabe en GPU de consumo: si, en principio, en tarjetas con al menos 8 GB de VRAM para Q4_K_M con contexto moderado; el autor no confirma este extremo.
- Opciones de despliegue: llama.cpp b13171 o posterior compatible (`llama-server`, `llama-cli`) y Ollama 0.40.22 (verificado con `ollama create` y `ollama run`).
- Parametros de muestreo de paridad con la evaluacion: temperatura 0,7, top-p 0,9, min-p 0,05, top-k desactivado. La prueba de humo tambien verifico temperatura 1,0, top-p 0,95, top-k 64, min-p 0,0.
- Latencia y throughput: no caracterizados por el autor. Tampoco se establece el rendimiento en dispositivos moviles ni el uso de memoria en ese escenario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media Sol (roleplay) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Daisy Gemma 4 E4B SFT (este) | 7.463.013.674 | 8.192 (verificado) | 58,21 | Apache 2.0 | GGUF Q4_K_M en Hugging Face |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | 67,22 | no disponible en la informacion | Modelo original de Google |
| Daisy-E2B (mismo estudio) | no disponible | 8.192 (verificado) | 53,29 | Apache 2.0 | GGUF en Hugging Face |
| Daisy E3 270M (mismo estudio) | 536.223.056 (BF16) | 8.192 (verificado) | 41,18 | Apache 2.0 | GGUF en Hugging Face |

El modelo base original supera al fine-tune en calidad global (67,22 frente a 58,21) y en cumplimiento de longitud, aunque el fine-tune mejora en continuidad Sol (79,2 % frente a 47,8 %) y en agencia mecanica en el modo Adaptive (10 frente a 6). El autor recomienda el modelo original como referencia real.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor lo declara explicitamente no listo para produccion y advierte de fallos esperables en estado de roleplay, seguimiento de instrucciones y agencia del jugador.
- Resultado negativo documentado: el modelo base original supera al fine-tune en la evaluacion interna; no debe presentarse como una mejora sobre Gemma 4 E4B.
- Cumplimiento de longitud degradado: el rango de 40-100 palabras cae de 80/120 a 25/120, con mediana de 35 palabras.
- Bucles de 4-gramas: se detectan 6 en modo Adaptive y 3 en modo Fixed, frente a 0 en el modelo original.
- Solo se publica una cuantizacion Q4_K_M y unicamente en formato GGUF de texto; no hay BF16 ni otros formatos de respaldo.
- La perplejidad reportada se calcula sobre una porcion de validacion privada pequena (cuatro fragmentos de 256 tokens) y es solo un diagnostico direccional.
- Las comprobaciones de humo son de sanidad (8 turnos por GGUF) y no garantizan comportamiento en prompts arbitrarios ni en horizontes largos.
- No se caracterizan memoria, latencia ni throughput; tampoco el rendimiento en dispositivos moviles.
- Idiomas soportados y sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado por el autor; aplicable el riesgo habitual de los modelos generativos.
- Licencia Apache 2.0 declarada, lo que en principio permite uso comercial, pero el autor desaconseja el uso en produccion por la calidad del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nicomanet/daisy-gemma4-e4b-sft-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio equivalente del mismo autor: https://huggingface.co/mxwashington/daisy-gemma4-e4b-sft-gguf
- llama.cpp (runtime b13171, commit 88405c1afe4557e6e90e078650d94d61a3a568aa): https://github.com/ggml-org/llama.cpp
- Ollama (version verificada 0.40.22): https://ollama.com
