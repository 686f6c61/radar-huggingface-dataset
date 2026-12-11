# PotatoForge/experiments

## Resumen

PotatoForge/experiments es un repositorio de artefactos experimentales publicados por el usuario PotatoForge sobre el modelo base lightx2v/Minimax-h3-Turbo. No se trata de un modelo entrenado desde cero, sino de un conjunto de adaptadores LoRA derivados por truncamiento SVD de los pesos originales de un LoRA de lightx2v para generación de vídeo (MiniMax H3 Turbo, variante `minimax_h3_fl2v_turbo_4step_v1.3_768p_comfyui_bf16`, de 1,96 GB). El autor declara explícitamente que los ficheros están "apenas probados".

El objetivo del repositorio es reducir el rango de los adaptadores LoRA originales a rango 1, con el fin de obtener ficheros mucho más pequeños (10-15 MB frente a 1,96 GB) que permitan inferencia de vídeo en 4 pasos con menor huella de memoria. Se ofrecen dos variantes: una con rango 1 por capa q, k y v por separado (15 MB) y otra con rango 1 sobre la capa fusionada q/k/v (10 MB).

La relevancia es acotada: es un experimento de compresión de adaptadores para un pipeline concreto de generación de vídeo en ComfyUI, no un modelo de lenguaje. La licencia MiniMax H3 Community License Agreement impone restricciones territoriales severas (excluye UE, Reino Unido, Corea del Sur y Estados Unidos), lo que limita su uso comercial en esos territorios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusión lightx2v/Minimax-h3-Turbo; truncamiento SVD a rango 1 |
| Parametros totales | no disponible (adaptadores de 10-15 MB; el modelo base no se detalla) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de generación de vídeo, no de texto) |
| Tipos de cuantizacion | pesos en bf16 en el repositorio; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponibles |
| Licencia | minimax-h3-community-license-agreement (Model Derivatives) |
| Formato de pesos | safetensors bf16 (ficheros LoRA) |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: parte del LoRA `minimax_h3_fl2v_turbo_4step_v1.3_768p_comfyui_bf16` publicado por lightx2v y aplica truncamiento SVD simple sobre los pesos para reducir su rango a 1. Se generan dos variantes: `..._rank1_per_qkv_bf16` (rango 1 independiente para q, k y v, 15 MB) y `..._rank1_bf16` (rango 1 sobre la capa fusionada q/k/v, 10 MB). El autor atribuye todo el crédito del entrenamiento a lightx2v y califica los ficheros como derivados modificados.

Los ajustes de inferencia documentados son: 4 pasos, sampler euler, scheduler simple, strength 1.0, video shift 6 y audio shift 3. El modelo base es un pipeline de generación de vídeo con audio (fl2v, frame-to-video) orientado a ComfyUI, en resolución 768p. No se aportan datos sobre el dataset de entrenamiento original, número de tokens, ni técnicas de RLHF/DPO, porque el repositorio solo contiene adaptadores truncados.

## Capacidades

- Generación de vídeo a partir de imagen o frame inicial (fl2v) mediante el pipeline MiniMax H3 Turbo, con 4 pasos de muestreo.
- Generación conjunta de vídeo y audio, según los parámetros audio shift y video shift documentados.
- Integración con ComfyUI mediante los ficheros LoRA en bf16.
- Compresión extrema del adaptador: los ficheros de rango 1 ocupan 10-15 MB frente a 1,96 GB del original.
- No se documentan capacidades de texto, razonamiento, código, tool calling, agentes ni multilingüismo; no aplica a este artefacto.
- No se documenta modo thinking, visión general ni audio más allá del audio generado en el vídeo.

## Casos de uso

- Pruebas de concepto en ComfyUI: cargar el LoRA de rango 1 `per_qkv` (15 MB) sobre el pipeline MiniMax H3 Turbo para validar que la generación de vídeo en 4 pasos sigue funcionando con un adaptador mínimo; el autor confirma que se renderizó un clip de baja resolución.
- Experimentación con compresión de adaptadores: usar estos ficheros como referencia para estudiar cuánto rendimiento se pierde al truncar un LoRA de vídeo a rango 1 mediante SVD.
- Despliegue con restricciones de almacenamiento: en entornos donde el LoRA original de 1,96 GB no cabe o no se quiere distribuir, la variante de 10-15 MB reduce el peso del artefacto en dos órdenes de magnitud.
- Comparación de variantes q/k/v frente a qkv fusionado: evaluar en un mismo prompt y semilla qué variante conserva mejor la calidad con 4 pasos, euler y simple.
- Reproducción de la muestra publicada: renderizar a 864×480 con 4 pasos usando el fichero `per_qkv` para contrastar con el vídeo de ejemplo incluido en el repositorio.
- Investigación sobre derivados de licencia: analizar cómo se aplican las cláusulas de Model Derivatives de la MiniMax H3 Community License a adaptadores truncados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo indica que con la variante `per_qkv` se renderizó "one low-resolution clip" y que la variante fusionada q/k/v "not rendered yet". No hay métricas objetivas de calidad (FVD, CLIP score, etc.) ni comparación cuantitativa con el LoRA original de 1,96 GB.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base MiniMax H3 Turbo y del pipeline de vídeo, no del tamaño del LoRA (10-15 MB).
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? No se puede determinar; el LoRA es mínimo, pero el modelo base de difusión de vídeo en bf16 a 768p requiere presumiblemente GPUs de gama alta. No hay datos confirmados.
- Opciones de despliegue: ComfyUI (el autor referencia el sufijo `comfyui` del LoRA original y los ajustes de sampler). No se documenta vLLM, llama.cpp, Ollama ni TGI, que no aplican a un pipeline de difusión de vídeo.
- Latencia y throughput: no disponibles. Solo se documenta la configuración de 4 pasos de muestreo.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PotatoForge/experiments (rank 1 per_qkv) | LoRA truncado rango 1 sobre MiniMax H3 Turbo | 15 MB | no aplica | 1 clip renderizado, sin métricas | MiniMax H3 Community License | Hugging Face, 0 descargas |
| PotatoForge/experiments (rank 1 qkv fusionado) | LoRA truncado rango 1 | 10 MB | no aplica | no renderizado | MiniMax H3 Community License | Hugging Face |
| lightx2v/Minimax-h3-Turbo (LoRA original) | LoRA completo | 1,96 GB | no aplica | referencia del autor | MiniMax H3 Community License | Hugging Face |

No se dispone de información sobre otros adaptadores LoRA comparables de rango reducido para MiniMax H3 Turbo en la información proporcionada.

## Limitaciones y advertencias

- El autor califica los ficheros como "experimental files, barely tested": solo una variante tiene un clip renderizado y la otra no se ha probado.
- El truncamiento SVD a rango 1 puede degradar sustancialmente la calidad del vídeo generado; no hay evaluación objetiva que lo descarte.
- La licencia MiniMax H3 Community License Agreement excluye explícitamente de su territorio la Unión Europea, el Reino Unido, Corea del Sur y Estados Unidos: no concede derechos en esos territorios, lo que afecta directamente a usuarios en España.
- Los ficheros son Model Derivatives bajo dicha licencia y quedan sujetos a sus restricciones de uso y a la Acceptable Use Policy.
- No se documentan idiomas, sesgos ni riesgos de alucinación; en un modelo de generación de vídeo el riesgo relevante es la generación de contenido sintético engañoso, sujeto a la política de uso aceptable.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado ni model card completa; la reproducibilidad depende de la configuración exacta de ComfyUI y del modelo base.
- No hay información sobre cuantizaciones alternativas ni sobre requisitos de hardware verificados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PotatoForge/experiments
- Modelo base (LoRA original): https://huggingface.co/lightx2v/Minimax-h3-Turbo
- Muestra de vídeo: https://huggingface.co/PotatoForge/experiments/blob/main/minimax_h3_rank1/samples/rank1_per_qkv_864x480_4step.mp4
- Licencia: https://huggingface.co/PotatoForge/experiments/blob/main/LICENSE
