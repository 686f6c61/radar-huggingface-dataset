# Yuyyxin/Llama-3-8B-Magpie-ThinkSafe-GRPO-Uniform-LoRA

## Resumen

Llama-3-8B-Magpie-ThinkSafe-GRPO-Uniform-LoRA es un adaptador LoRA de PEFT publicado por el usuario Yuyyxin sobre el modelo base Magpie-Align/Llama-3-8B-Magpie-Align-v0.1, una variante afinada de Llama 3 8B. No es un modelo completo, sino pesos delta que deben cargarse junto a los pesos originales del checkpoint base (revision f5f3f0151b3841898b82ebd2138b5bf2f86e8ac3).

El adaptador se entrena con GRPO (Group Relative Policy Optimization) uniforme sobre 32.500 ejemplos del dataset ThinkSafe, usando Qwen3Guard-Gen-8B como modelo de recompensa para puntuar la seguridad de las generaciones. El objetivo declarado es estudiar cómo evoluciona el comportamiento del modelo a lo largo del entrenamiento de seguridad, por lo que se publican checkpoints intermedios (pasos 100, 1000 y 2032) para investigación.

Es relevante porque documenta una receta reproducible de alineamiento de seguridad con RL sobre un modelo de 8B y ofrece checkpoints intermedios para analizar dinámicas de entrenamiento. El repositorio ocupa 4,0 GB e incluye el adaptador final en la raíz y cada checkpoint como subcarpeta PEFT independiente. No está pensado para producción: la propia model card advierte de que el texto generado puede ser inseguro o inexacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3 8B) con adaptadores LoRA (PEFT) |
| Parametros totales | 8B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Llama 3 8B) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | No disponible |
| Licencia | llama3 (Meta Llama 3 Community License) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |
| Rango LoRA | 128 |
| Alpha LoRA | 256 |
| Checkpoints publicados | 100, 1000 y 2032 (3 de 21) |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Magpie-Align/Llama-3-8B-Magpie-Align-v0.1, un Llama 3 8B afinado con datos Magpie. El entrenamiento usa GRPO uniforme con 32.500 ejemplos de ThinkSafe, ocho generaciones por prompt y Qwen3Guard-Gen-8B como modelo de recompensa para evaluar la seguridad de cada respuesta. La configuración LoRA emplea rango 128 y alpha 256, con los modulos objetivo listados en orden alfabetico en la configuracion del adaptador.

El adaptador final corresponde al paso de optimizador 2032. Se publican tres checkpoints (100, 1000 y 2032) de los 21 existentes, cada uno como subcarpeta PEFT independiente, con el proposito explicito de investigar la evolucion del comportamiento durante el entrenamiento de seguridad. Los pesos son los guardados originales del entrenamiento; se excluyen los pesos base, los ejemplos de entrenamiento, los estados del optimizador y las pruebas de humo. El repositorio incluye un archivo SHA256SUMS para verificar la integridad de los ficheros.

## Capacidades

- Generacion de texto en ingles y otros idiomas segun el modelo base Llama 3 8B (idiomas exactos no disponibles).
- Comportamiento orientado a seguridad: el adaptador se entrena para reducir respuestas inseguras segun la recompensa de Qwen3Guard-Gen-8B.
- Razonamiento y generacion de codigo heredados del base Magpie-Align/Llama-3-8B-Magpie-Align-v0.1.
- Soporte de chat mediante la plantilla de chat del modelo base, con parada en token de fin de turno o fin de texto.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Investigacion sobre dinamicas de entrenamiento de seguridad: comparar los checkpoints 100, 1000 y 2032 permite analizar como cambia la tasa de respuestas seguras o inseguras a lo largo del RL con GRPO.
- Evaluacion de modelos de recompensa: usar el adaptador como caso de estudio para medir la eficacia de Qwen3Guard-Gen-8B como reward model en tareas de seguridad.
- Analisis de alineamiento con LoRA: estudiar el efecto de rango 128 y alpha 256 en la deriva de comportamiento respecto al base Magpie-Align.
- Experimentos academicos de RLHF/GRPO: reproducir o comparar la receta GRPO uniforme con ocho generaciones por prompt sobre ThinkSafe.
- Base para ablaciones de seguridad: cargar distintos checkpoints y medir diferencias en benchmarks de toxicidad o rechazo de peticiones daninas.
- Prototipado de filtros de contenido: usar las salidas del adaptador como senal auxiliar en pipelines de moderacion, siempre con evaluacion previa por checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 8B parametros; en bfloat16 requiere aproximadamente 16 GB de VRAM solo para pesos, mas overhead de activaciones y cache KV. El adaptador LoRA anade una cantidad marginal de memoria.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16 con contexto moderado.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en bfloat16 con contexto limitado; en GPUs de 16 GB seria necesario cuantizar el base o reducir contexto.
- Opciones de despliegue: carga mediante transformers + peft (segun el ejemplo de la model card); el adaptador puede fusionarse con el base para servirlo con vLLM, TGI o llama.cpp tras conversion a GGUF, aunque no se documenta un flujo oficial.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-Magpie-ThinkSafe-GRPO-Uniform-LoRA (este) | 8B base + LoRA | No disponible | Seguridad con GRPO sobre ThinkSafe | llama3 | Hugging Face, 20 descargas |
| Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 | 8B | No disponible | Alineamiento general con datos Magpie | llama3 | Hugging Face (modelo base) |
| Meta Llama 3 8B Instruct | 8B | 8.192 tokens (segun documentacion de Llama 3) | Instrucciones generales | llama3 | Hugging Face, ampliamente usado |

La comparativa se limita a modelos de la misma familia y tamano; no se dispone de datos de rendimiento para comparar cuantitativamente.

## Limitaciones y advertencias

- La model card advierte explicitamente de que el texto generado puede ser inseguro o inexacto; no es apta para produccion sin evaluacion por checkpoint.
- Los checkpoints estan pensados para investigacion sobre la evolucion del comportamiento durante el entrenamiento de seguridad, no como modelo final alineado.
- Riesgo de alucinacion heredado del base Llama 3 8B; no se documentan mitigaciones adicionales.
- Sesgos conocidos del modelo base Llama 3 8B; no se documentan analisis de sesgo especificos del adaptador.
- Restricciones de licencia: se aplica la Meta Llama 3 Community License y su politica de uso aceptable; el uso comercial esta sujeto a dichos terminos.
- El adaptador requiere cargar el modelo base con la revision exacta f5f3f0151b3841898b82ebd2138b5bf2f86e8ac3; usar pesos fusionados o revisiones distintas puede alterar el comportamiento.
- Solo se publican 3 de los 21 checkpoints del entrenamiento; no se dispone de estados del optimizador ni de los ejemplos de entrenamiento.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- No se documentan capacidades de tool calling, agentes ni contexto extendido.

## Enlaces

- Hugging Face: https://huggingface.co/Yuyyxin/Llama-3-8B-Magpie-ThinkSafe-GRPO-Uniform-LoRA
- Modelo base: https://huggingface.co/Magpie-Align/Llama-3-8B-Magpie-Align-v0.1/tree/f5f3f0151b3841898b82ebd2138b5bf2f86e8ac3
- Integridad de ficheros: SHA256SUMS en el repositorio del adaptador
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
