# PollikLabs/PollikAI-1.1-GGUF

## Resumen

PollikAI-1.1-GGUF es la exportacion en formato GGUF de PollikAI 1.1, un modelo de chat en ingles de 97.536.768 parametros entrenado desde cero por Sylbobek (Proyecto Afterday). El modelo base original es ProjectAfterday/PollikAI-1.1 y esta version ha sido publicada por PollikLabs, con licencia MIT. Su relevancia principal no es competitiva frente a modelos grandes, sino experimental: implementa una arquitectura propia (MLP GELU de doble proyeccion, RoPE de mitades separadas y un pre-tokenizador personalizado) que requiere un build modificado de llama.cpp.

El modelo tiene una ventana de contexto de tan solo 1.024 tokens (incluida la respuesta) y esta orientado a conversacion en ingles. Su tamano de 97,5 millones de parametros lo hace apto para ejecucion en CPU (requiere AVX2, FMA y F16C) y en GPUs de gama baja, con artefactos que van de 63,3 MB (Q4\_K\_M) a 195,7 MB (F16). La principal advertencia es que no es compatible de forma garantizada con llama.cpp estandar, Ollama ni LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer propio (MLP GELU de doble proyeccion, RoPE de mitades separadas, pre-tokenizador personalizado) |
| Parametros totales | 97.536.768 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (incluida la respuesta) |
| Tipos de cuantizacion | F16, Q8\_0 (por defecto), Q6\_K, Q5\_K\_M, Q4\_K\_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

PollikAI 1.1 es un transformer auto-regresivo de 97,5 millones de parametros entrenado desde cero en ingles. La model card detalla tres particularidades tecnicas: una MLP con dos proyecciones y activacion GELU, RoPE de mitades separadas (split-half RoPE) y un pre-tokenizador propio. El checkpoint base figura como RC5 Solo (H40). No se publican datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF, DPO o alguna otra fase de alineamiento; esos datos no estan disponibles.

La consecuencia practica de la arquitectura custom es que el modelo exige un build parcheado de llama.cpp (commit 0fd7adf8e96a15903f4d77e452b23c9eddfe1151 mas un `pollik.patch`) y su propio ejecutable C++ `pollik-gguf`. Se incluye un runner para Windows x64 con chat interactivo, comandos `/reset` y `/exit`, y una opcion de consulta puntual por linea de comandos.

## Capacidades

- Generacion de texto conversacional en ingles, con turnos multi-intercambio dentro de un contexto de 1.024 tokens.
- Inferencia en CPU sin Python (binario Windows x64, requisitos AVX2, FMA y F16C).
- Ejecucion con cuantizaciones muy ligeras (desde 63,3 MB en Q4\_K\_M) y verificacion de fidelidad de tokens frente al checkpoint FP32 original incluida en `verification.json`.
- No hay soporte documentado de tool calling, function calling ni razonamiento multi-paso.
- No hay capacidades de vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles; no se documenta soporte de otros idiomas.

## Casos de uso

- Aprendizaje y experimentacion con arquitecturas custom: el modelo sirve para estudiar como se implementan variantes de MLP y RoPE desde cero y como se integran en llama.cpp mediante un parche, usando el codigo y el patch liberados en el repositorio.
- Pruebas de concepto de chat local en Windows sin dependencias de Python: el runner `pollik-gguf.exe` con `start.bat` permite lanzar un chat interactivo en equipos de CPU con AVX2, algo util para entornos educativos o de laboratorio.
- Validacion de pipelines de cuantizacion: los artefactos de F16 a Q4\_K\_M y `verification.json` permiten comprobar el efecto de cada nivel de cuantizacion comparando los tokens de mayor puntuacion contra el checkpoint FP32.
- Benchmarking de inferencia en CPU: su tamano de 97,5 millones de parametros lo convierte en una referencia ligera para medir latencia y throughput en CPU sin necesidad de GPU.
- Evaluacion de riesgos y alucinacion en modelos pequenos: el propio autor documenta alucinacion, repeticion y perdida de contexto, por lo que puede usarse como caso de estudio para disenar filtros y guardarrailes.
- Subproyectos de investigacion sobre pre-tokenizacion: el pre-tokenizador personalizado y el split-half RoPE permiten experimentar con variaciones del pipeline de tokenizacion en un modelo de acceso abierto bajo MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria estimada para inferencia (tamano de los artefactos): F16, 195,7 MB; Q8\_0, 104,3 MB; Q6\_K, 80,6 MB; Q5\_K\_M, 71,7 MB; Q4\_K\_M, 63,3 MB. Los valores corresponden al tamano del archivo, no a la RAM pico del proceso.
- CPU: requisito explicito de AVX2, FMA y F16C para el runner incluido de Windows x64.
- GPU: no disponible. No se documentan GPU recomendadas ni pruebas en RTX, A100 o H100.
- Compatibilidad en consumer GPU: no garantizada. La model card indica que la compatibilidad con llama.cpp estandar, Ollama y LM Studio no esta asegurada, por lo que el despliegue en GPU no esta documentado.
- Opciones de despliegue: build propio de llama.cpp con `pollik.patch` (target `pollik-gguf`) y el ejecutable Windows incluido. No se documenta compatibilidad con vLLM, Ollama, TGI ni llama.cpp upstream.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PollikAI-1.1-GGUF | 97,5 M | 1.024 tokens | Sin benchmarks publicados | MIT | GGUF en Hugging Face, requiere build parcheado de llama.cpp |
| PollikAI-1.1 (base) | 97,5 M | 1.024 tokens | Sin benchmarks publicados | MIT | Checkpoint original en Hugging Face |
| Alternativas de misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de modelos comparables de la misma categoria con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Contexto muy reducido: 1.024 tokens incluyendo la respuesta limita conversaciones largas y documentos extensos.
- Riesgo de alucinacion, repeticion y perdida de referencias a mensajes anteriores, reconocido explicitamente por el autor.
- Monolingue: solo ingles; no hay soporte documentado de espanol ni de otros idiomas.
- Compatibilidad fragil: necesita un build custom de llama.cpp (parche sobre un commit concreto) y un binario propio; llama.cpp estandar, Ollama y LM Studio no estan garantizados.
- Requisitos de CPU especificos (AVX2, FMA, F16C): no se ejecuta en procesadores antiguos ni en ARM.
- La verificacion de las cuantizaciones mide coincidencia de token de maxima puntuacion en 8 prompts cortos y 4 posiciones, no la calidad global de las respuestas.
- Ejecucion de binarios: el runner se distribuye como ejecutable para Windows x64; el autor recomienda revisar el codigo fuente o compilarlo uno mismo antes de ejecutarlo.
- Licencia MIT para el modelo y el codigo del proyecto, pero con terminos de terceros adicionales: la licencia de llama.cpp y el aviso de WordNet deben revisarse por separado.
- Uso comercial: la licencia MIT lo permite, pero el estado experimental del modelo y la falta de benchmarks desaconsejan su uso en produccion.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/PollikLabs/PollikAI-1.1-GGUF
- Modelo base: https://huggingface.co/ProjectAfterday/PollikAI-1.1
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de llama.cpp referenciado: 0fd7adf8e96a15903f4d77e452b23c9eddfe1151
