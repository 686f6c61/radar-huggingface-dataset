# StatsGary/qwen2.5-0.5b-instruct-gsm8k-dpo

## Resumen

StatsGary/qwen2.5-0.5b-instruct-gsm8k-dpo es un modelo de generacion de texto de 0,5B de parametros derivado de Qwen2.5-0.5B-Instruct, desarrollado por StatsGary como parte de su serie educativa de post-entrenamiento (hug-and-tune, entrega 3). El modelo parte de la version SFT de la entrega 1 (StatsGary/qwen2.5-0.5b-instruct-gsm8k-think-sft) y se somete a una fase de Optimizacion de Preferencias Directas (DPO) sobre 1.716 pares de intentos propios de resolver problemas de GSM8K, donde un intento correcto es preferido frente a uno incorrecto segun un verificador exacto de respuesta.

Su proposito principal es pedagogico: ilustrar como aplicar DPO, IPO, KTO y ORPO a un modelo pequeno de razonamiento matematico y documentar el colapso observado con tasas de aprendizaje altas. No esta pensado para uso en produccion sino como referencia reproducible de tecnicas de post-entrenamiento con preferencias.

El modelo es relevante por su caracter didactico y por publicar curvas comparativas de varios algoritmos de optimizacion por preferencias sobre un mismo conjunto de datos, aunque su tamano de 0,5B y su evaluacion limitada (400 de las 1.319 preguntas de test de GSM8K) restringen su utilidad practica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (etiqueta qwen2, libreria transformers) |
| Parametros totales | 494.032.768 (0,5B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; sin variantes GGUF publicadas) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen2 con 494 millones de parametros. Se obtiene a partir del checkpoint base StatsGary/qwen2.5-0.5b-instruct-gsm8k-think-sft mediante DPO con $\beta$ = 0,1, tasa de aprendizaje 1e-05 y LoRA de rango 16 que se fusiona en los pesos finales. El conjunto de preferencias consta de 1.716 pares generados a partir de intentos propios del modelo sobre problemas de entrenamiento de GSM8K: la respuesta correcta (verificada por coincidencia exacta de la respuesta final) es la preferida, y la incorrecta la rechazada.

No se realizo entrenamiento adicional con RLHF ni con datos externos aparte de openai/gsm8k. La model card reporta ademas experimentos comparativos con IPO, KTO y ORPO a tasa de aprendizaje 5e-05, no publicados como checkpoints, y documenta que DPO y KTO con esa tasa colapsan (las respuestas preferidas se vuelven mucho menos probables y las salidas mas largas y peor formateadas), razon por la que el modelo publicado emplea 1e-05. El prompt de sistema recomendado pide razonar paso a paso dentro de etiquetas think y devolver solo el numero final dentro de etiquetas answer.

## Capacidades

- Generacion de texto en ingles con estilo conversacional.
- Resolucion de problemas matematicos de nivel escolar (GSM8K) con razonamiento paso a paso y respuesta final en formato etiquetado.
- Modo de razonamiento explicito mediante etiquetas think seguidas de la respuesta final entre etiquetas answer.
- Generacion de texto general heredada de Qwen2.5-0.5B-Instruct.
- Soporte de tool calling y function calling: no disponible (no documentado en la informacion proporcionada).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitado a ingles segun los metadatos.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Experimentacion docente con DPO: el modelo sirve como ejemplo reproducible para explicar como construir pares de preferencia a partir de salidas propias del modelo y aplicar DPO frente a IPO, KTO u ORPO.
- Comparacion de algoritmos de preferencias: el cuaderno asociado permite reproducir las curvas de exactitud de los cuatro metodos sobre GSM8K y entender el efecto de la tasa de aprendizaje y de $\beta$.
- Evaluacion de pipelines de post-entrenamiento: util para validar implementaciones de DPO con LoRA fusionada y cuantificacion en bfloat16 sobre un caso controlado.
- Prototipado de verificadores de respuesta: los pares etiquetados por coincidencia exacta permiten ensayar estrategias de extraccion de respuesta y comprobacion automatica sobre salidas con etiquetas think y answer.
- Generacion de texto corto en ingles en entornos muy restringidos de memoria: un modelo de 0,5B en bfloat16 ocupa aproximadamente 1 GB de pesos, adecuado para demostraciones locales.
- Estudio de alucinacion y colapso de preferencias: sirve para observar como tasas de aprendizaje altas degradan el formato y la calidad de las respuestas en modelos pequenos.

## Benchmarks y rendimiento

Exactitud con decodificacion voraz sobre 400 problemas de test de GSM8K (los mismos que en la entrega 1), con intervalos bootstrap al 95 %:

| Modelo | Exactitud | Intervalo 95 % |
|---|---|---|
| Modelo SFT de la entrega 1 (punto de partida) | 0,360 | 0,315 a 0,407 |
| DPO, tasa de aprendizaje 5e-05 | 0,105 | 0,077 a 0,138 |
| IPO, tasa de aprendizaje 5e-05 | 0,388 | 0,340 a 0,435 |
| KTO, tasa de aprendizaje 5e-05 | 0,200 | 0,163 a 0,242 |
| ORPO, tasa de aprendizaje 5e-05 | 0,388 | 0,340 a 0,435 |
| DPO, tasa de aprendizaje 1e-05 | 0,323 | 0,278 a 0,370 |
| Este modelo (DPO, 1e-05, bfloat16) | 0,375 | 0,330 a 0,420 |

Frente al punto de partida, la diferencia es de +0,015 con un intervalo de confianza del 95 % de -0,025 a +0,053, es decir, sin diferencia clara. No se han reportado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en bfloat16 para los pesos (494M de parametros), mas la memoria del contexto y de los estados de atencion. La longitud de contexto no esta documentada, por lo que el pico real depende del maximo configurado.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; tarjetas consumidoras como GTX 1660, RTX 3060 o RTX 4090 funcionan sin problema, y tambien A100 o H100 para simulaciones en lote.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 2 GB o mas; tambien es viable en CPU para pruebas puntuales.
- Opciones de despliegue: transformers con el pipeline text-generation, text-generation-inference (etiqueta text-generation-inference y endpoints_compatible), y potencialmente llama.cpp u Ollama tras conversion manual a GGUF, aunque el autor no publica checkpoints GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (400 problemas) | Licencia |
|---|---|---|---|---|
| Este modelo (DPO sobre SFT, 1e-05) | 0,5B | no disponible | 0,375 | Apache 2.0 |
| StatsGary/qwen2.5-0.5b-instruct-gsm8k-think-sft | 0,5B | no disponible | 0,360 | Apache 2.0 |
| DPO, 5e-05 (mismo autor, no publicado) | 0,5B | no disponible | 0,105 | no disponible |
| IPO / ORPO, 5e-05 (mismo autor, no publicados) | 0,5B | no disponible | 0,388 | no disponible |

No se han proporcionado comparaciones con modelos externos de la misma categoria (por ejemplo, Qwen2.5-Math-0.5B u otros modelos matematicos pequenos), por lo que la comparativa se limita a las variantes del propio autor.

## Limitaciones y advertencias

- Modelo muy pequeno (0,5B) con proposito docente: comete errores aritmeticos y de razonamiento; no debe confiarse en sus respuestas para aplicaciones reales.
- Evaluado solo sobre 400 de las 1.319 preguntas de test de GSM8K, con intervalos de confianza amplios que impiden afirmar una mejora clara sobre el modelo SFT de partida.
- Entrenamiento offline: los pares de preferencia se recogieron una sola vez antes del entrenamiento, sin bucle iterativo.
- El autor documenta que DPO y KTO a tasa 5e-05 colapsan; el modelo publicado usa 1e-05, un ajuste sensible que puede no generalizar a otros conjuntos de datos.
- Soporte linguistico limitado a ingles.
- Restricciones de licencia: Apache 2.0, uso comercial permitido con atribucion y sin garantias; las salidas del modelo siguen sujetas a las limitaciones anteriores.
- Riesgo de alucinacion en problemas matematicos fuera de la distribucion de GSM8K y en peticiones generales.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de esas funciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StatsGary/qwen2.5-0.5b-instruct-gsm8k-dpo
- Modelo base (entrega 1 SFT): https://huggingface.co/StatsGary/qwen2.5-0.5b-instruct-gsm8k-think-sft
- Repositorio hug-and-tune (cuaderno PT03_dpo_ipo_kto_orpo.ipynb): https://github.com/StatsGary/hug-and-tune
- Conjunto de datos GSM8K: https://huggingface.co/datasets/openai/gsm8k
