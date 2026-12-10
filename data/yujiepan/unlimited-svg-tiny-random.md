# yujiepan/unlimited-svg-tiny-random

## Resumen

`yujiepan/unlimited-svg-tiny-random` es un checkpoint diminuto de inicialización aleatoria construido a partir de `baidu/Unlimited-SVG`, un modelo multimodal orientado a la generación de gráficos vectoriales SVG a partir de imágenes y texto. Lo publica el usuario yujiepan con el propósito explícito de servir como banco de pruebas para depuración e integración: no es un modelo entrenado ni apto para uso en producción, sino una réplica estructural reducida que conserva la topología del modelo original con anchuras y profundidades mínimas.

El modelo original del que deriva, Unlimited-SVG, combina un codificador visual doble (un ViT de SAM y un CLIP-L) con un decodificador de texto basado en una torre DeepSeek-V2-MoE adaptada a la generación de SVG. Este checkpoint tiny reproduce esa arquitectura híbrida: mantiene la atención no-MLA, el enrutamiento MoE con expertos compartidos y el proyector lineal, pero reduce la torre de texto a 4 capas y 32 dimensiones ocultas, y los codificadores visuales a profundidades y anchuras mínimas.

Con 9.022.048 parámetros totales en BF16 (18,08 MB en un único `model.safetensors`), su relevancia es puramente práctica: permite validar pipelines de carga, `trust_remote_code`, preprocesado de imágenes a 512x512 y el método `infer` sin necesidad de GPU de gran capacidad ni de descargar los 6,67 GB del checkpoint completo. Es útil para tests de CI, desarrollo de integraciones y verificación de contratos de API.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal hibrida: codificador visual SAM ViT + CLIP-L con proyector lineal, decodificador de texto DeepSeek-V2-MoE (atencion no-MLA, MoE con expertos compartidos) |
| Parametros totales | 9.022.048 |
| Parametros activos | no disponible (MoE con 16 expertos enrutados, top-k 6, 2 expertos compartidos; el desglose de activos no se publica) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos serializados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16), un unico archivo `model.safetensors` de 18,08 MB |

## Arquitectura y entrenamiento

El checkpoint replica la estructura de `baidu/Unlimited-SVG` con dimensiones reducidas. La torre de texto es un transformer tipo DeepSeek-V2-MoE con 4 capas y anchura oculta de 32, atencion con 4 cabezas Q y 4 KV de dimension 32, MLP densa de anchura 256 y MLP de experto de 64. Mantiene 16 expertos enrutados con top-k 6 y 2 expertos compartidos, y una capa densa antes del primer bloque MoE. Conserva la atención no-MLA y el esquema de enrutamiento del original.

El codificador visual combina un SAM ViT de profundidad 6 y anchura 32 con bloques de atención global en las capas 2 y 5, un neck SAM de 8 canales y downsampling a 16 y 32, y un CLIP-L de profundidad 4, anchura 32 y 4 cabezas. El proyector lineal va de 64 a 32 dimensiones. El vocabulario es de 129.280 tokens sin embeddings atados, idéntico al del modelo fuente. El método `infer` sigue apuntando a entradas de 512x512.

No hay entrenamiento: los pesos son de inicialización aleatoria, según declara el autor. No se especifican tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO, porque no existen en este checkpoint. La innovación técnica relevante es la fidelidad estructural al modelo original, que permite probar el código personalizado (`custom_code`) y el flujo de inferencia con recursos mínimos.

## Capacidades

- Carga y ejecución mediante `transformers` con `trust_remote_code=True`, `torch_dtype=torch.bfloat16` y `attn_implementation="eager"`.
- Método `infer` que acepta un prompt con marcador `<image>`, una ruta de imagen, un directorio de salida y parámetros `base_size`, `image_size`, `crop_mode` y `eval_mode`.
- Preprocesado de imágenes a 512x512 con el pipeline del modelo original.
- Estructura MoE funcional (enrutamiento, expertos compartidos) para validar el grafo computacional.
- Generación de texto: no fiable, al ser pesos aleatorios; el autor no la presenta como capacidad real.
- Tool calling, agentes, razonamiento multi-paso, capacidades multilingües y modo thinking: no disponibles ni documentadas.

## Casos de uso

- Tests de integración en CI: cargar el checkpoint y ejecutar `infer` con una imagen sintética de 512x512 para verificar que el pipeline de `transformers` y el `custom_code` funcionan tras cambios de versión.
- Desarrollo de wrappers y servidores de inferencia: validar contratos de API (entrada de imagen, prompt, parámetros de recorte) sin consumir VRAM ni ancho de banda del checkpoint completo.
- Depuración de preprocesado visual: comprobar el layout de parches, la cadencia de atención global de SAM y el downsampling del neck con tensores pequeños.
- Verificación de enrutamiento MoE: inspeccionar que top-k 6 con 2 expertos compartidos se activa correctamente en el grafo reducido antes de portar cambios al modelo grande.
- Pruebas de compatibilidad de cuantización y serialización: validar carga de safetensors BF16 y conversiones a otros formatos en un entorno ligero.
- Docencia y experimentación: estudiar la arquitectura híbrida SAM+CLIP+MoE sin necesidad de hardware especializado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un checkpoint de inicialización aleatoria, cualquier métrica de calidad (MMLU, HumanEval, GSM8K, evaluación de SVG) carecería de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en BF16 (9,02 M de parámetros, 18,08 MB de pesos); el pico lo determina el preprocesado de la imagen a 512x512 y las activaciones, no los pesos.
- GPU recomendadas: cualquier GPU con soporte BF16; el ejemplo del autor usa `.cuda()` sin especificar modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para pruebas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `attn_implementation="eager"`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| yujiepan/unlimited-svg-tiny-random | 9,02 M | no disponible | no disponible | Hugging Face | Checkpoint aleatorio de depuración |
| baidu/Unlimited-SVG | 3,34 B (BF16) | no disponible | no disponible | Hugging Face | Modelo fuente completo, 6,67 GB |
| Otros checkpoints tiny de prueba | variable | no disponible | variable | Hugging Face | No se dispone de comparativas publicadas |

No se conocen benchmarks ni alternativas directamente comparables en la misma categoría de prueba.

## Limitaciones y advertencias

- Pesos de inicialización aleatoria: las salidas no tienen significado; no debe usarse para generación real ni evaluación de calidad.
- No es un modelo entrenado: no ha visto datos, por lo que no hay sesgos aprendidos, pero tampoco capacidad útil.
- Licencia no disponible: no se puede asumir permiso de uso comercial; hay que consultar la licencia del modelo base `baidu/Unlimited-SVG`.
- Idiomas no declarados: no hay garantía de soporte multilingüe.
- Longitud de contexto no documentada.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar el `custom_code` antes de usarlo en entornos sensibles.
- El autor indica que el repositorio fue generado por GPT-6.1-Sol; verificar la procedencia de los scripts `.meta/` antes de confiar en ellos.
- No apto para producción: su función es exclusivamente de prueba y depuración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yujiepan/unlimited-svg-tiny-random
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Script de creación: `.meta/create_model.py` (dentro del repositorio)
- Estructura del modelo: `.meta/model.log` (dentro del repositorio)
- Entorno: `.meta/env.json` (dentro del repositorio)
