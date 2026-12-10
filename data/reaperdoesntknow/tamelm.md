# reaperdoesntknow/TameLM

## Resumen

TameLM es un checkpoint de lenguaje de tipo experimental publicado por el usuario reaperdoesntknow en Hugging Face bajo el identificador `reaperdoesntknow/TameLM`. Se trata de una implementación de arquitectura propia denominada TAMELM (model type `tamelm_two_axis`), que combina atención enrutada, atención de profundidad y una mezcla de expertos (MoE) sin descarte de tokens. El modelo tiene 1.431.506.840 parámetros totales según los pesos en safetensors, con 12 capas, dimensión de embedding de 768, 32 cabezas de consulta y 2 cabezas clave/valor, y una ventana de secuencia configurada de 8192 tokens.

La relevancia de este artefacto es fundamentalmente de investigación: explora una configuración arquitectónica concreta (atención con backend FlexAttention, expertos con backend agrupado, y un mecanismo de razonamiento fold/unfold con 3 pasos y 2 ranuras) más que competir en capacidades demostradas. La propia model card advierte explícitamente que no se documentan receta de entrenamiento completa, informes de evaluación reproducibles ni puntuaciones de benchmarks, y que los nombres de arquitectura describen la implementación, no una habilidad de razonamiento medida.

El modelo se distribuye como código personalizado de Transformers (no como arquitectura integrada), con `auto_map` que enlaza `AutoConfig` a `TAMEConfig` y `AutoModelForCausalLM` a `TAMELM`. El repositorio ocupa 11,5 GB e incluye pesos, configuración, tokenizer y el archivo `modeling_tamelm.py`. No declara licencia ni idiomas soportados, lo que limita su uso en producción sin una revisión legal y técnica previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAMELM (`tamelm_two_axis`), transformer con atención enrutada, atención de profundidad y MoE sin descarte |
| Parametros totales | 1.431.506.840 |
| Parametros activos | no disponible (MoE con 16 expertos y top-k 2, sin desglose de activos publicado) |
| Longitud de contexto | 8192 tokens (máximo configurado) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en float32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (sin licencia declarada en el repositorio) |
| Formato de pesos | safetensors (configuración en `config.json`, código en `modeling_tamelm.py`) |

## Arquitectura y entrenamiento

La arquitectura TAMELM se define en `config.json` con 12 capas, dimensión de embedding 768, 32 cabezas de consulta y 2 cabezas clave/valor (atención con compartición de KV), 16 expertos con top-k 2 y dimensión oculta de experto 1536. Incorpora un modo de profundidad `attention` con dimensión 256, 8 cabezas de profundidad y 4 ranuras. El backend de atención es `flex` (FlexAttention) y el de expertos es `grouped` (GEMM agrupado con Triton), con alternativas densas/de referencia incluidas en la implementación. La exportación incluye además la implementación `FoldUnfoldReasoning` con `reasoning_mode="fold_unfold"`, 3 pasos de razonamiento, 2 ranuras, 4 cabezas, lectura directa, plegado inicial, revisita completa y sesgo de posición relativa, junto con embeddings sinusoidales y 2 bancos de expertos con top-k 2 por banco.

No se documenta la receta de entrenamiento: la model card indica que no se especifican conjuntos de datos ni sus licencias, preprocesado, duración o número de tokens, ajustes de optimizador, hardware ni criterios de selección de checkpoint. Tampoco se reporta si hubo RLHF, DPO u otra fase de alineamiento. La dtype configurada es `float32`, y la versión de Transformers registrada es 5.5.0, dato que la propia card califica como metadato de exportación y no como bloqueo de dependencias probado. La innovación técnica declarada es la combinación de atención enrutada, atención de profundidad y MoE sin descarte, pero no se aportan métricas que la validen.

## Capacidades

- Generación de texto autoregresiva como tarea principal (`pipeline: text-generation`), sujeta a la evaluación independiente que el usuario realice.
- Arquitectura MoE con 16 expertos y top-k 2, orientada a activar un subconjunto de parámetros por token.
- Mecanismo de razonamiento fold/unfold configurado con 3 pasos y 2 ranuras, aunque sin resultados medidos de razonamiento publicados.
- Atención de profundidad con 4 ranuras y 8 cabezas, como componente arquitectónico adicional.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad demostrada.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación de arquitecturas MoE: el modelo sirve como banco de pruebas para estudiar el enrutamiento con 16 expertos y top-k 2, y comparar el backend agrupado con la alternativa densa incluida en `modeling_tamelm.py`.
- Estudio de atención de profundidad: las 4 ranuras y 8 cabezas de profundidad permiten experimentar con mecanismos de cómputo iterativo sobre la representación, evaluando su efecto en tareas controladas de laboratorio.
- Análisis de mecanismos fold/unfold: la configuración `FoldUnfoldReasoning` con 3 pasos y revisita completa se puede instrumentar para medir cómo evoluciona la representación interna a lo largo de los pasos, sin asumir mejoras de razonamiento.
- Reproducibilidad de código personalizado: al incluir `modeling_tamelm.py` y `auto_map`, el repositorio permite auditar la implementación, fijar una revisión concreta y verificar la carga del checkpoint en un entorno controlado.
- Experimentos de atención con FlexAttention: el backend `flex` permite probar variantes de máscara y patrones de atención en GPU compatibles, comparando latencia y uso de memoria frente al backend denso.
- Evaluación de riesgos en modelos sin licencia: útil como caso de estudio sobre artefactos publicados sin licencia, sin idiomas declarados y sin evaluación reproducible, para diseñar protocolos de revisión antes de cualquier despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma explícitamente que no se aportan puntuaciones de benchmarks, mejoras comparativas ni garantías de preparación para producción.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: los 1.431.506.840 parámetros ocupan aproximadamente 5,7 GB solo en pesos; con estados de activación, caché y buffers de atención, el requisito práctico supera esa cifra y depende de la longitud de secuencia.
- GPU recomendadas: no disponible; la model card no especifica hardware validado. El backend FlexAttention y el GEMM agrupado con Triton requieren GPUs y versiones de paquetes compatibles, no detalladas.
- Cabe en GPU de consumo: no confirmado. Por tamaño de pesos en float32 podría caber en GPUs con 12-24 GB de VRAM, pero no hay validación publicada de carga y generación extremo a extremo.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y revisión fijada; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y al ser código personalizado es improbable que funcionen sin adaptación.
- Latencia y throughput estimados: no disponible. La configuración `use_cache=false` implica recómputo completo en cada paso, lo que penaliza la generación autoregresiva.

## Comparativa con modelos similares

No disponible. La model card no identifica modelos comparables de la misma categoría, y la combinación específica de atención enrutada, atención de profundidad y MoE sin descarte no tiene equivalentes directos documentados en la información proporcionada.

## Limitaciones y advertencias

- Sin licencia declarada: no se puede asumir uso comercial, redistribución ni despliegue sin confirmar los términos con el propietario del repositorio; `THIRD_PARTY_NOTICES.txt` no constituye una licencia global del checkpoint.
- Sin informe de evaluación reproducible: no hay benchmarks, comparativas ni criterios de selección de checkpoint, por lo que no se puede afirmar calidad de generación, razonamiento o código.
- Riesgo de alucinación y sesgos: la propia card advierte de que la salida puede ser incorrecta, sesgada o insegura y no debe usarse sin verificación independiente en decisiones consecuentes.
- Idiomas no declarados: se desconoce la cobertura lingüística y la calidad en castellano u otros idiomas.
- Contexto configurado de 8192 tokens sin evidencia de calidad en contexto largo: la card subraya que un límite configurado no es prueba de rendimiento probado.
- Código personalizado con ejecución remota: requiere revisar `modeling_tamelm.py` antes de habilitar `trust_remote_code` y fijar una revisión del repositorio para reproducibilidad.
- `use_cache=false`: la generación no usa caché KV, lo que incrementa el coste computacional por token.
- Dtype float32: los pesos no se publican en formatos cuantizados, lo que limita el despliegue en hardware modesto.
- Sin receta de entrenamiento ni datos: imposible auditar procedencia, licencias de datos o posibles memorizaciones.
- Estado de investigación: no es un modelo listo para producción ni se ofrece garantía de inferencia independiente del hardware.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reaperdoesntknow/TameLM
- Archivos del repositorio: https://huggingface.co/reaperdoesntknow/TameLM/tree/main
- Configuración publicada: https://huggingface.co/reaperdoesntknow/TameLM/blob/main/config.json
- Implementación del modelo: https://huggingface.co/reaperdoesntknow/TameLM/blob/main/modeling_tamelm.py
