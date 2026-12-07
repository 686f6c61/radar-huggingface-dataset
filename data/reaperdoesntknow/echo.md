# reaperdoesntknow/echo

## Resumen

echo es un checkpoint de investigación publicado por el usuario reaperdoesntknow en Hugging Face bajo la implementación TAMELM (tipo `tamelm_two_axis`). No es una arquitectura nativa de Transformers: requiere código personalizado (`modeling_tamelm.py`) y ejecución con `trust_remote_code`. El modelo tiene 707.140.400 parámetros totales y combina atención enrutada, atención de profundidad y una capa de mezcla de expertos (MoE) sin descarte de tokens (dropless).

La relevancia de este artefacto es puramente arquitectónica: explora una configuración concreta de atención y MoE sobre 12 capas, dimensión de embedding 1024, 16 cabezas de consulta y 4 de clave/valor, con 4 expertos y top-k 2. El autor declara explícitamente que la model card documenta los artefactos publicados y no demuestra capacidad de razonamiento ni rendimiento en benchmarks.

El contexto configurado es de 1024 tokens, un valor muy limitado para uso práctico, y el repositorio no incluye receta de entrenamiento, datos, evaluación reproducible ni licencia. Por tanto, debe tratarse como material de estudio de una arquitectura, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAMELM (tipo `tamelm_two_axis`), transformer con atención enrutada, atención de profundidad y MoE dropless |
| Parametros totales | 707.140.400 |
| Parametros activos | no disponible (MoE con 4 expertos y top-k 2; el número de parámetros activos por token no se publica) |
| Longitud de contexto | 1024 tokens (máximo configurado) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors con dtype configurado float32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica que no se declara licencia a nivel de repositorio) |
| Formato de pesos | safetensors, con código de modelado personalizado (`modeling_tamelm.py`) |

Otros parámetros registrados en `config.json`: 12 capas, dimensión de embedding 1024, 16 cabezas de consulta, 4 cabezas clave/valor, 4 expertos con top-k 2, dimensión oculta de experto 4096, modo de profundidad `attention`, dimensión de profundidad 768, 8 cabezas de profundidad, 16 slots de profundidad, backend de atención `flex`, backend de expertos `grouped`, vocabulario 49152, dtype configurado float32, versión de Transformers registrada 5.5.0 y `use_cache` desactivado.

## Arquitectura y entrenamiento

La arquitectura es un transformer de 12 capas con dos mecanismos diferenciales: atención enrutada (routed attention) y atención de profundidad (depth attention) sobre 16 slots con dimensión 768 y 8 cabezas. La capa de mezcla de expertos es dropless, con 4 expertos de dimensión oculta 4096 y enrutamiento top-k 2, lo que implica que cada token activa la mitad de los expertos disponibles. El export selecciona el backend de atención `flex` (FlexAttention de PyTorch), mientras que el export separado `Echo_R` usa el backend `dense`; el autor aclara que esta diferencia de configuración no establece linaje de entrenamiento ni equivalencia entre pesos.

No se documenta la receta de entrenamiento: ni datasets ni sus licencias, ni preprocesado, ni duración o número de tokens, ni ajustes de optimizador, ni hardware, ni criterios de selección de checkpoints. Tampoco se indica si hubo RLHF, DPO u otra fase de alineamiento. La innovación técnica declarada es la combinación de atención enrutada, atención de profundidad y MoE dropless, con aceleración opcional mediante CUDA FlexAttention y Triton grouped-GEMM, cuya compatibilidad depende del runtime, el hardware y los paquetes instalados.

## Capacidades

- Generación de texto autoregresiva mediante `AutoModelForCausalLM` con la clase `TAMELM`.
- Arquitectura MoE con enrutamiento top-k 2 sobre 4 expertos, orientada a explorar eficiencia computacional por token.
- Atención de profundidad con 16 slots, un mecanismo no estándar que el autor enmarca como objeto de investigación.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- No se declaran capacidades de código, matemáticas ni razonamiento evaluadas.

## Casos de uso

- Investigación de arquitecturas de atención: el modelo permite estudiar el comportamiento de la atención enrutada y la atención de profundidad en un checkpoint pequeño (707 M de parámetros) sobre el que se puede instrumentar el flujo de atención capa a capa.
- Estudio de enrutamiento MoE: con 4 expertos y top-k 2, sirve para analizar balance de carga, colapso de expertos y patrones de enrutamiento por token en un entorno controlado.
- Comparación de backends de atención: el par de exports `flex` y `dense` permite medir diferencias de latencia y memoria entre FlexAttention y atención densa sobre los mismos hiperparámetros.
- Docencia y divulgación: un modelo de 707 M con código de modelado legible es útil para explicar mecanismos de atención no convencionales en cursos o talleres, siempre con verificación independiente de las salidas.
- Pruebas de integración de código personalizado: útil para validar pipelines de carga con `trust_remote_code`, `auto_map` y versionado de revisiones en entornos de CI.
- Experimentos de micro-ajuste sobre arquitecturas no estándar: permite probar si las técnicas habituales (LoRA, congelación selectiva) se transfieren a un modelo con atención enrutada y MoE dropless.
- No es adecuado para atención al cliente, generación de código en producción ni aplicaciones con requisitos de contexto largo, dado el límite de 1024 tokens y la ausencia de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explícitamente que no se afirman puntuaciones de benchmark, mejoras comparativas ni garantías de preparación para producción.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 2,8 GB solo para pesos (707 M × 4 bytes), más activaciones y caché; con overhead de runtime, un entorno de 6-8 GB es razonable, aunque no hay medición publicada.
- VRAM estimada con cuantización: no disponible; el repositorio no publica pesos GGUF ni recetas de cuantización.
- GPU recomendadas: no hay recomendación del autor. Por tamaño, cualquier GPU consumer con 8 GB o más (RTX 3060, 4060, 4070, 4090) debería poder cargar los pesos, sujeto a la compatibilidad de FlexAttention y Triton grouped-GEMM.
- Cabe en GPU consumer: sí, por tamaño de parámetros; la viabilidad real depende de que el código personalizado y los backends opcionales funcionen en el hardware concreto.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía documentada. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors con código custom complica su uso en esos motores.
- Latencia y throughput: no disponible. El autor indica que no se ha validado una receta de carga y generación de extremo a extremo ni se ofrece garantía de inferencia independiente del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| echo (reaperdoesntknow) | 707 M | 1024 | TAMELM con atención enrutada, atención de profundidad y MoE dropless | no disponible | Hugging Face, requiere código custom |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada. La comparación con modelos de tamaño similar (por ejemplo, familias densas de 0,5-1 B parámetros) no puede sustentarse con datos de rendimiento porque este checkpoint no publica benchmarks.

## Limitaciones y advertencias

- Ausencia total de evaluación: no hay benchmarks, ni informe de evaluación reproducible, ni métricas de calidad; cualquier uso en producción carece de base empírica.
- Contexto muy limitado: 1024 tokens configurados, insuficiente para documentos largos, conversaciones multi-turno extensas o bases de código.
- Sin licencia declarada: no se puede asumir uso comercial, redistribución ni modificación; hay que confirmar los términos con el propietario del repositorio.
- Código personalizado: requiere `trust_remote_code` y revisión previa de `modeling_tamelm.py`; el `auto_map` apunta a `TAMEConfig` y `TAMELM`, no a clases nativas de Transformers.
- Dependencias frágiles: la versión de Transformers registrada (5.5.0) es metadato de export, no un lockfile probado; los backends FlexAttention y Triton grouped-GEMM dependen del runtime y del hardware.
- `use_cache` desactivado en la configuración: la generación puede ser más lenta al no reutilizar la caché KV por defecto.
- Riesgo de alucinación y sesgos: no evaluados ni documentados; el autor advierte que la salida puede ser incorrecta, sesgada o insegura y que no debe usarse sin verificación independiente en decisiones consecuentes.
- Idiomas y datos de entrenamiento desconocidos: imposibilita estimar cobertura lingüística o sesgos de dominio.
- Sin linaje claro respecto a `Echo_R`: el autor niega equivalencia entre ambos exports pese a compartir nombre de familia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reaperdoesntknow/echo
- Ficheros del repositorio: https://huggingface.co/reaperdoesntknow/echo/tree/main
- Configuración publicada: https://huggingface.co/reaperdoesntknow/echo/blob/main/config.json
- Implementación del modelo: https://huggingface.co/reaperdoesntknow/echo/blob/main/modeling_tamelm.py
