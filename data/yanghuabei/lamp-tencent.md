# yanghuabei/LAMP-Tencent

## Resumen

LAMP (Lightweight Action-effect Multidimensional Planner) es un predictor ligero de efectos de edición de imagen desarrollado conjuntamente por Shanghai Jiao Tong University, Peking University, MIT y Tencent. Su componente central, denominado ϕ (phi), estima de forma condicionada a la acción cómo cambiarán las puntuaciones de un evaluador multidimensional antes de ejecutar un modelo de edición de imagen de caja negra. El problema que resuelve es concreto: diagnosticar un defecto en una imagen no indica cuál de las posibles ediciones introduce menos efectos secundarios, por lo que LAMP predice el efecto de cada candidata y permite planificar antes de editar.

El modelo no es un generador de imágenes ni un modelo de lenguaje: es un módulo de predicción de atribución que opera sobre características congeladas de CLIP ViT-B/16, las quince puntuaciones actuales del rúbric del evaluador y veintitrés características estructurales (cuadro delimitador, one-hot de acción y delta previo). Con esa entrada produce un vector de quince cambios de puntuación por dimensión, probabilidades de superación de cuatro restricciones duras y un indicador auxiliar de residuo.

Es relevante ahora porque ejemplifica el patrón de "predecir antes de actuar" en pipelines agénticos multimodales: en lugar de invocar repetidamente un editor opaco y caro, el agente consulta un predictor barato para seleccionar la edición con mejor perfil de efectos secundarios. El checkpoint principal `v1_1_cold_extra.pt` alcanza un MAE de 0,339 y un Spearman medio por dimensión de 0,271 sobre 120 ediciones retenidas de quince tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor de atribución condicionado a acción sobre características CLIP congeladas; cabeza MLP con características estructurales |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual) |
| Tipos de cuantizacion | no disponible (checkpoints `.pt` en precisión de entrenamiento; sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no disponible (entrada textual vía embedding CLIP; sin declaración de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch `.pt` (diccionario con `state_dict` y `meta`) |

## Arquitectura y entrenamiento

ϕ es un predictor ligero que combina tres fuentes de entrada: embeddings de imagen y de texto de acción procedentes de un codificador CLIP congelado (ViT-B/16 de OpenAI en la mayoría de variantes, ViT-B-16-SigLIP de WebLI en `v4_siglip`), las quince puntuaciones actuales del rúbric del evaluador y veintitrés características estructurales (4 de cuadro delimitador, 4 de one-hot de acción y 15 del delta previo). La salida se descompone en `delta_hat` (15 dimensiones de cambio de puntuación), probabilidades de paso de cuatro restricciones duras (integridad de logotipo, legalidad de texto, identidad de producto y cumplimiento de marca) y un indicador auxiliar de residuo.

El repositorio publica siete checkpoints que documentan el proceso de diseño: una referencia de cabeza aleatoria sin entrenar (`v0_zero_shot`), un predictor básico de arranque en frío sin características estructurales (`v1_cold`), el predictor principal con veintitrés características (`v1_1_cold_extra`), una variante de arranque en caliente con datos mixtos (`v2_warm`, 391 ediciones), una variante con cabezas independientes por dimensión (`v3_single_head`), una variante con codificador SigLIP (`v4_siglip`) y una ablación sin embedding de texto de acción (`v5_zero_action`). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Predicción del cambio de puntuación en quince dimensiones del rúbric de evaluación de edición de imagen.
- Estimación de probabilidad de superación de cuatro restricciones duras: integridad de logotipo, legalidad de texto, identidad de producto y cumplimiento de marca.
- Condicionamiento a la acción de edición mediante embedding textual y one-hot de acción.
- Integración de características estructurales (cuadro delimitador, delta previo de puntuaciones) para refinar la predicción.
- Selección y planificación de ediciones: permite comparar candidatas antes de invocar el editor de caja negra.
- Soporte de dos codificadores visuales alternativos (CLIP ViT-B/16 y SigLIP ViT-B-16).
- No incluye generación de texto, código, matemáticas, visión generativa, tool calling ni razonamiento multi-paso autónomo; esas capacidades residen en el agente que orquesta ϕ.

## Casos de uso

- Planificación de edición publicitaria: antes de aplicar un cambio de logotipo o texto, el agente consulta ϕ para estimar si la edición degradará la integridad del logotipo o el cumplimiento de marca, y descarta candidatas con alta probabilidad de fallo en restricciones duras.
- Control de calidad en pipelines de edición automatizada: ϕ actúa como filtro previo que reduce el número de invocaciones al editor de caja negra, seleccionando solo las ediciones con delta de puntuación favorable.
- Edición de producto en comercio electrónico: dado un defecto detectado en la imagen de un producto, ϕ estima qué acción (recorte, recolocación, sustitución de fondo) preserva mejor la identidad del producto y la legalidad del texto.
- Agente multimodal con verificación previa: en un bucle agéntico, ϕ proporciona la señal de valor esperado de cada acción antes de ejecutarla, permitiendo planificación con presupuesto limitado de llamadas al editor.
- Investigación en evaluación de editores de imagen: ϕ sirve como modelo de atribución reproducible para analizar qué dimensiones del rúbric se ven afectadas por cada tipo de edición sobre un conjunto de tareas.
- Ajuste de políticas de edición: al comparar las variantes `v1_cold`, `v2_warm` y `v1_1_cold_extra`, los equipos pueden calibrar cuánta información estructural necesitan para su dominio antes de desplegar el predictor.

## Benchmarks y rendimiento

| Checkpoint | MAE de test (↓) | Spearman medio por dimensión (↑) | Ediciones de test |
|---|---:|---:|---:|
| `v1_1_cold_extra.pt` (principal) | 0,339 | 0,271 | 120 |
| `v0_zero_shot.pt` (cabeza aleatoria) | 0,367 | 0,023 | 120 |
| `v1_cold.pt` | 0,349 | 0,125 | 120 |
| `v2_warm.pt` | 0,380 | 0,209 | 391 |
| `v3_single_head.pt` | 0,355 | 0,175 | 120 |
| `v4_siglip.pt` | 0,350 | 0,152 | 120 |
| `v5_zero_action.pt` | 0,342 | 0,269 | 120 |

F1 de restricciones duras del checkpoint principal: integridad de logotipo 0,974; legalidad de texto 1,000; identidad de producto 0,979; cumplimiento de marca 0,987. Las métricas provienen del `.test.json` de cada checkpoint y los conjuntos de evaluación no están emparejados entre variantes (`v2_warm` usa 391 ediciones frente a 120 en el resto), por lo que las diferencias de MAE entre variantes son descriptivas y no una comparación controlada. Las métricas miden la predicción del cambio de puntuación del evaluador, no el acuerdo con anotadores humanos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un predictor ligero sobre características CLIP congeladas, la huella del modelo ϕ es reducida y el cuello de botella es el codificador CLIP ViT-B/16, que requiere aproximadamente 1-2 GB en FP16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el codificador CLIP y el predictor; A100, H100, RTX 4090 o RTX 3090 son suficientes y en la mayoría de casos sobredimensionadas.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060 o superiores; también es viable en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch 2.3 o superior mediante el paquete `scoreact` del repositorio GitHub; no se publican integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| LAMP ϕ (`v1_1_cold_extra`) | Predictor de efectos de edición condicionado a acción | no disponible | no aplica | Apache-2.0 | Checkpoints `.pt` en HF + código en GitHub |
| CLIP ViT-B/16 (OpenAI) | Codificador imagen-texto | ~150 M | 77 tokens | MIT | Pesos públicos, ampliamente integrado |
| SigLIP ViT-B-16 (WebLI) | Codificador imagen-texto | ~150 M | no aplica | Apache-2.0 | Pesos públicos en HF |

No se dispone de información sobre otros predictores de efectos de edición comparables en la documentación proporcionada.

## Limitaciones y advertencias

- ϕ no es un editor de imagen: el editor, el evaluador y el codificador CLIP no están incluidos en el repositorio; deben obtenerse por separado.
- Las métricas predicen cambios de puntuación del evaluador, no la calidad percibida por humanos; no hay validación de acuerdo humano publicada.
- Los conjuntos de test no están emparejados entre variantes, lo que impide comparaciones controladas de MAE entre checkpoints.
- El modelo depende de un rúbric de quince dimensiones y cuatro restricciones duras específicas; su uso fuera de ese esquema requiere reentrenamiento o adaptación.
- Riesgo de alucinación estructural: al ser un predictor de regresión, puede producir deltas plausibles pero incorrectos en ediciones fuera de la distribución de entrenamiento.
- No se declaran idiomas soportados ni sesgos conocidos; la cobertura multilingüe del embedding de acción no está documentada.
- Licencia Apache-2.0 permite uso comercial, pero el codificador CLIP subyacente tiene su propia licencia (MIT para OpenAI CLIP) que debe respetarse.
- No se publican requisitos de hardware ni latencias, por lo que el dimensionamiento en producción debe medirse empíricamente.

## Enlaces

- Hugging Face: https://huggingface.co/yanghuabei/LAMP-Tencent
- Repositorio GitHub: https://github.com/Yanghuabei-design/LAMP-Tencent
- Paper arXiv: https://arxiv.org/abs/2612.07127
- Licencia: https://github.com/Yanghuabei-design/LAMP-Tencent/blob/main/LICENSE
