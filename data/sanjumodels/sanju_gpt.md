# sanjumodels/sanju_gpt

## Resumen

sanju_gpt es un modelo de lenguaje experimental de tipo decoder-only Transformer, desarrollado por Sanjay Bhoye (sanjumodels) como proyecto educativo. Con 1.927.680 parámetros, 4 capas, 4 cabezas de atención y un tamaño oculto de 192, está diseñado para ejecutarse íntegramente en el navegador mediante JavaScript puro, sin servidor ni API externa.

El modelo opera a nivel de bytes: cada token es un byte UTF-8 individual (vocabulario de 257 tokens, con el token 256 como EOS), lo que elimina la necesidad de un tokenizador BPE con fusiones. Su ventana de contexto es de solo 256 bytes, lo que limita drásticamente las conversaciones y las entradas largas.

Se entrenó desde cero con predicción del siguiente token a nivel de byte sobre novelas en inglés y pequeñas conversaciones sintéticas, seguido de un ajuste fino para diálogo. Es relevante como ejemplo reproducible de inferencia local en el navegador y como caso de estudio de arquitecturas diminutas, no como asistente de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only personalizada (`agents.transformer.Model`) |
| Parámetros totales | 1.927.680 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 bytes |
| Tipos de cuantización | no disponible (pesos en F32) |
| Idiomas soportados | inglés (otros alfabetos funcionan a nivel de byte, calidad no fiable) |
| Licencia | no disponible |
| Formato de pesos | safetensors (F32, ~7,4 MB) |

## Arquitectura y entrenamiento

Se trata de un Transformer decoder-only con 4 capas, 4 cabezas de atención, dimensión oculta de 192 y dimensión feed-forward de 768. Usa embeddings posicionales aprendidos con 256 posiciones y embeddings no atados (no tied embeddings). El vocabulario consta de 257 tokens: los bytes UTF-8 0–255 más el token 256 como fin de secuencia. El tokenizador es byte-level sin fusiones, por lo que `tokenizer.json` asigna directamente cada byte a su ID.

El entrenamiento se realizó desde cero con predicción del siguiente token a nivel de byte sobre novelas en inglés y conversaciones sintéticas breves, seguido de un ajuste fino específico para diálogo. No se dispone de información sobre número de tokens de entrenamiento, composición exacta del dataset ni sobre el uso de RLHF o DPO. El formato de chat esperado alterna turnos `User:` y `Assistant:`, y la generación se detiene al alcanzar el token EOS o cuando el modelo escribe `\nUser:`.

## Capacidades

- Generación de texto en inglés a nivel de byte, orientada a respuestas de diálogo breves.
- Continuación de texto narrativo, dada su exposición a novelas en inglés durante el entrenamiento.
- Conversación multi-turno muy limitada: solo los últimos 256 bytes del historial formateado son visibles.
- Inferencia local en el navegador mediante el motor `engine.js` en JavaScript puro, sin WebAssembly ni librerías externas.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- No se ha documentado modo de razonamiento explícito (etiquetas think) ni capacidades de visión o audio.
- Capacidad multilingüe muy limitada: aunque puede procesar otros alfabetos a nivel de byte, la calidad no es fiable.

## Casos de uso

- Demostración educativa de inferencia en el navegador: el sitio sanjugpt.vercel.app descarga `model.safetensors` y ejecuta el modelo localmente en JavaScript, sin subir datos ni usar API, lo que sirve para ilustrar un pipeline completo de despliegue cliente-side.
- Prototipado de interfaces de chat sin backend: el motor `engine.js` expone `streamReply` con parámetros de muestreo (temperatura 0,55, top-k 20, límite de 160 tokens), útil para probar flujos de UI conversacional en entornos sin servidor.
- Estudio de tokenización byte-level: al carecer de fusiones, permite analizar cómo un modelo diminuto aprende representaciones directamente sobre bytes UTF-8 y comparar con tokenizadores BPE.
- Banco de pruebas para estudiantes de ML: con 1,93 M de parámetros y 4 capas, es viable reentrenar o modificar la arquitectura en hardware modesto para prácticas de implementación de Transformers desde cero.
- Generación de continuaciones narrativas cortas: su entrenamiento sobre novelas en inglés permite experimentar con completaciones de texto breve, aunque con repeticiones frecuentes.
- Evaluación de motores de inferencia ligeros: sirve como caso límite para medir overhead de parseo de safetensors y ejecución de matrices pequeñas en JavaScript frente a runtimes nativos como llama.cpp o Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 50 MB en F32 (los pesos ocupan ~7,4 MB), sin necesidad de GPU.
- GPU recomendadas: no requiere GPU; funciona íntegramente en CPU, incluso en el navegador del cliente.
- Cabe en cualquier GPU de consumo y también en dispositivos móviles, dado su tamaño inferior a 2 M de parámetros.
- Opciones de despliegue: motor propio `engine.js` en el navegador (JavaScript puro) y carga de pesos con el código original de entrenamiento en Python (`agents/transformer.py`, `agents/bundle.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de información oficial que permita comparar sanju_gpt con alternativas de la misma categoría. Como referencia estructural, otros modelos diminutos de dominio público suelen oscilar entre 1 M y 100 M de parámetros, pero no se dispone aquí de especificaciones verificadas de competidores concretos.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanju_gpt | 1.927.680 | 256 bytes | no disponible | Hugging Face (sanjumodels/sanju_gpt) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Tamaño muy reducido (1,93 M de parámetros): las respuestas pueden ser repetitivas, perder el hilo y afirmar hechos incorrectos con frecuencia.
- No está ajustado a instrucciones en sentido general; el entrenamiento se centró en novelas en inglés y diálogos sintéticos breves.
- Contexto de solo 256 bytes: las conversaciones y preguntas largas se truncan, lo que rompe la coherencia en diálogos multi-turno.
- Idioma principal inglés; otros alfabetos se procesan a nivel de byte, pero la calidad no es fiable.
- Es un modelo educativo y experimental, no un asistente de propósito general; no debe usarse en producción para tareas críticas.
- Licencia no disponible: no es posible confirmar los términos de uso comercial ni de redistribución.
- No hay datos sobre sesgos específicos, aunque el entrenamiento sobre novelas en inglés puede introducir sesgos culturales y de género propios del corpus.

## Enlaces

- Hugging Face: https://huggingface.co/sanjumodels/sanju_gpt
- Demo en navegador: https://sanjugpt.vercel.app
- LinkedIn del autor: https://www.linkedin.com/in/sanjay-bhoye-862912421/
- GitHub del autor: https://github.com/sanjay102432
