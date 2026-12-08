# Z3NN001/finQwen0.5-MLX-8bit

## Resumen

finQwen0.5-MLX-8bit es un ajuste fino del modelo Qwen3.5-4B desarrollado por Z3NN001 (Z3NN-AI) orientado a la explicacion de conceptos financieros, de inversion y de contabilidad. El modelo parte del checkpoint instructivo de Qwen3.5-4B y se ha entrenado mediante LoRA SFT (posteriormente fusionado en bf16) sobre un conjunto de datos sintetico privado que cubre 207 conceptos core: ratios (PER, EV/EBITDA, ROE, ROIC), valoracion (DCF, Gordon, CAPM, WACC), renta fija (duracion, convexidad, YTM), estados financieros, riesgo y finanzas del comportamiento.

La relevancia del modelo es doble. Por un lado, es un banco de pruebas de 4B parametros para una metodologia de ajuste fino que el autor pretende aplicar despues a modelos mayores. Por otro, demuestra un comportamiento diferencial frente al modelo base: segun la model card, reduce en un 93 % las respuestas incorrectas (de 29 a 2), triplica las respuestas plenamente correctas (de 40 a 123) y elimina las preguntas sin responder (el base dejaba 15 de 207 sin contestar por agotar el limite de razonamiento). Es, explicitamente, un explicador y no una calculadora.

La distribucion se realiza en formato MLX cuantizado a 8 bits (unos 4,2 GB), pensado para Apple Silicon y ejecutable en cualquier Mac con 16 GB de memoria unificada. La licencia es Apache 2.0 y cubre cinco idiomas: espanol (es-ES), ingles, frances, aleman y portugues (pt-PT). El modelo razona primero en ingles dentro de etiquetas think y responde en el idioma del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), ajuste fino con LoRA fusionado |
| Parametros totales | 4.205.751.296 (4,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso max length 8.192) |
| Tipos de cuantizacion | 8 bits (formato MLX); el repo solo distribuye la variante 8-bit |
| Idiomas soportados | es, en, fr, de, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |
| Tamano del repo | 4,5 GB |
| Modelo base | Qwen/Qwen3.5-4B |
| Parametros entrenables (LoRA) | 21,2 M (0,47 % del total) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3.5 con 4,2 B de parametros. El ajuste se realizo con LoRA SFT usando Unsloth y TRL, con la perdida calculada unicamente sobre los turnos del asistente. La configuracion LoRA fue r=16, alpha=32, dropout=0, aplicada a las proyecciones q/k/v/o/gate/up/down del modelo de lenguaje, lo que supone 21,2 M de parametros entrenables (0,47 %). Posteriormente la LoRA se fusiono en el modelo base en bf16 y se cuantizo a 8 bits en formato MLX.

El dataset de entrenamiento es sintetico y privado: 17.747 ejemplos de entrenamiento y 495 de validacion, aproximadamente 10,3 M de tokens, con un 60 % de trazas de razonamiento y cinco idiomas. Cada concepto dispone de una ficha de referencia verificada contra fuentes publicas (Wikipedia, paginas IAS/IFRS). Las trazas de razonamiento fueron generadas por modelos abiertos locales (Gemma 4 26B-A4B, MiniCPM-V 4.7) a partir de esas fichas y validadas con scripts que comprueban idioma, fuga de contexto, cifras que deben provenir de la ficha y signos de comparacion. El dataset incluye ademas relaciones entre conceptos, inversiones de formulas, trampas de conceptos inventados, rechazos de consejo personal, identidad y chat general respondido por el modelo base. El entrenamiento se ejecuto durante 2 epocas (2.220 pasos), con batch 1 y acumulacion 16, lr 2e-4 coseno, warm-up del 4 %, weight decay 0,01, AdamW 8-bit y longitud maxima de 8.192, en una A100 SXM4 de 40 GB durante aproximadamente 2 horas. La perdida de validacion evoluciono de 0,654 a 0,518 sin senales de sobreajuste. Se probo una variante con DPO que fue descartada por no aportar mejoras.

## Capacidades

- Explicacion de 207 conceptos financieros, de inversion y contabilidad: definicion, para que sirve, formula, ejemplo resuelto y advertencias sobre cuando enganan.
- Razonamiento previo a la respuesta en ingles dentro de etiquetas think, con respuesta en el idioma del usuario (mediana de aproximadamente 330 palabras de razonamiento, maximo de 650 en el test de 207 preguntas).
- Multilingue en espanol (es-ES), ingles, frances, aleman y portugues (pt-PT).
- Reconocimiento de preguntas fuera de su ambito y rechazo explicito de conceptos inventados que suenan reales.
- Inversion de formulas y comprobaciones de coherencia numerica ("tiene sentido esta cifra").
- Formatos de respuesta variados y trampas de conceptos inventados.
- Rechazo de consejo de inversion personal.
- Conversacion general heredada del modelo base (se conservaron ejemplos de chat general con y sin razonamiento para no perder habilidades generales).
- No dispone de tool calling ni function calling documentado; tampoco se documentan capacidades de vision, audio ni agentes multi-paso.

## Casos de uso

- Formacion financiera interna: el modelo explica ratios y conceptos contables a empleados junior con definicion, formula y ejemplo, lo que encaja con su entrenamiento especifico sobre 207 conceptos y su capacidad de responder en cinco idiomas.
- Soporte a analistas en revision de informes: dado un concepto o una cifra, el modelo aclara que indica y cuando resulta enganoso, util como capa de explicacion sobre herramientas de analisis ya existentes.
- Atencion al cliente en banca o fintech: puede responder dudas conceptuales sobre productos (que es el YTM, que mide el ROIC) en el idioma del usuario, aunque no debe usarse para cifras de mercado en tiempo real.
- Generacion de material didactico: redaccion de fichas y glosarios multilingues sobre conceptos financieros, con la salvedad de revisar manualmente los ejemplos numericos.
- Formacion en contabilidad y finanzas del comportamiento: explicacion de sesgos y conceptos de behavioral finance dentro del alcance entrenado.
- Prototipado en Apple Silicon: al ejecutarse en MLX 8-bit sobre cualquier Mac con 16 GB, sirve para validar flujos de asistente financiero en local sin GPU dedicada.
- Filtro de conceptos inventados: el modelo esta entrenado para rechazar terminos que suenan reales pero no existen, lo que puede usarse como verificador preliminar en pipelines de documentacion financiera.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluacion interna del autor sobre 207 preguntas de explicacion (una por concepto, repartidas entre los cinco idiomas), con dos revisores externos: un modelo comercial (Gemini) y uno local (Qwen4-35B-A3B), con verificacion manual de cada respuesta marcada como incorrecta.

| Metrica | finQwen0.5 | Qwen3.5-4B (base) |
|---|---|---|
| Respuestas incorrectas | 2 | 29 |
| Respuestas plenamente correctas | 123 | 40 |
| Preguntas sin responder | 0 | 15 |
| Tiempo total del test (207 preguntas) | 38 min | ~110 min |

En la revision con Gemini, finQwen0.5 obtuvo 172 respuestas correctas, 34 menores (25 de ellas solo errores gramaticales en frances, aleman o portugues) y 1 incorrecta; tras la revision manual, aproximadamente 5 de 207 respuestas podrian dar una idea erronea a un aprendiz. Las 207 respuestas se emitieron en el idioma de la pregunta y cerraron su razonamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 4,2 GB de pesos en 8 bits; en Apple Silicon se ejecuta con 16 GB de memoria unificada.
- Plataforma objetivo: Apple Silicon (MLX). No se distribuyen pesos GGUF ni safetensors para CUDA en el repositorio.
- GPU dedicadas: no aplica para esta variante MLX; el entrenamiento se realizo en una A100 SXM4 de 40 GB.
- Cabe en GPU de consumo: si, en Macs con 16 GB o mas; en GPU dedicadas seria necesario convertir el modelo a otro formato, no disponible en el repo.
- Opciones de despliegue: mlx_lm, oMLX y LM Studio.
- Parametros recomendados: temperature 0 (greedy), repetition penalty 1,0, razonamiento activado (por defecto) y max new tokens >= 4096.
- Latencia y throughput: el autor reporta aproximadamente 3 veces mas rapido que el modelo base en el test de 207 preguntas (38 min frente a ~110 min), sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finQwen0.5-MLX-8bit | 4,2 B | No disponible | Finanzas (explicador, 207 conceptos) | Apache 2.0 | MLX 8-bit, Hugging Face |
| Qwen3.5-4B (base) | 4,2 B | No disponible | Proposito general | Apache 2.0 (segun modelo base) | Multiples formatos |
| Gemma 4 26B-A4B | 26 B (MoE) | No disponible | Proposito general | No disponible en la informacion | Usado como generador de datos |
| Qwen4-35B-A3B | 35 B (MoE) | No disponible | Proposito general | No disponible en la informacion | Usado como juez local |

La comparacion directa solo es posible con el modelo base, sobre el que el autor reporta las mejoras ya citadas. No se dispone de datos de benchmarks frente a otros modelos financieros especializados.

## Limitaciones y advertencias

- Es un explicador, no una calculadora: comete errores aritmeticos en ejemplos resueltos; las cifras deben verificarse con calculadora, Python u hoja de calculo.
- No dispone de datos de mercado ni conoce precios o cifras actuales de empresas.
- No ofrece consejo de inversion; esta entrenado para rechazar consejo personal.
- Fuera de sus 207 conceptos, las respuestas provienen del modelo base sin revision.
- Aproximadamente 5 de 207 respuestas de la evaluacion podrian dar una idea erronea a un aprendiz (signo invertido en sorpresa de resultados negativa, venta en corto descrita como prestamo del activo, confusion entre cash ratio y quick ratio, contradiccion sobre la fiscalidad de los TIPS estadounidenses).
- Se detectaron errores gramaticales menores en frances, aleman y portugues (25 casos en la evaluacion).
- Una respuesta contuvo un caracter chino suelto.
- Modelo experimental: el autor lo describe como banco de pruebas para una metodologia que se aplicara a modelos mayores.
- La distribucion es exclusivamente MLX 8-bit; no hay variantes GGUF, bf16 ni para CUDA en el repositorio.
- La licencia Apache 2.0 permite uso comercial, pero la calidad en dominios fuera del alcance no esta garantizada.
- No se documentan capacidades de tool calling, agentes ni vision, por lo que no debe asumirse su disponibilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Z3NN001/finQwen0.5-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Base usada en el entrenamiento (Unsloth): https://huggingface.co/unsloth/Qwen3.5-4B
- Libreria MLX LM: https://github.com/ml-explore/mlx-lm
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- PEFT: https://github.com/huggingface/peft
