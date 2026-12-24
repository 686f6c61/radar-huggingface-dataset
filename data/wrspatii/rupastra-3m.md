# wrspatii/rupastra-3M

## Resumen

Rupastra text-to-image 3M es un modelo autoregresivo compacto desarrollado por wrspatii (WRSPATI) para la generacion de personajes de pixel-art a partir de descripciones textuales. Con solo 3.273.488 parametros unicos, explora la generacion de imagenes con un presupuesto de parametros muy bajo mediante una arquitectura Transformer personalizada que combina atencion agrupada de doble query (GQDA), embeddings posicionales rotatorios 2D multimodales (RoPE-2D) y embeddings factorizados de bajo rango con peso compartido.

El modelo se entreno desde cero sobre el conjunto de datos `m1guelpf/nouns`, compuesto por 49.859 muestras. Genera imagenes RGB de 64x64 pixeles, que pueden ampliarse a 512x512 mediante interpolacion por vecino mas cercano para conservar la estetica de pixel-art. Su secuencia combinada es de 96 tokens: 32 de texto y 64 parches de imagen.

Su relevancia actual reside en demostrar que es posible entrenar un generador texto-imagen funcional en el rango de 3 millones de parametros, con licencia Apache 2.0 y pesos en safetensors, lo que facilita su ejecucion en hardware muy modesto y su estudio como caso de arquitecturas personalizadas en el ecosistema Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer personalizado GQDA (`RupastraFastForConditionalGeneration`), autoregresivo |
| Parametros totales | 3.273.488 (~3,27 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 96 tokens (32 de texto + 64 parches de imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

Detalles adicionales de configuracion: 6 capas, `d_model = 192`, 6 cabezas de query y 2 cabezas key-value, `ffn_dim = 512` con activacion SwiGLU, rango de embedding factorizado `r = 64`, rejilla latente 16x16, tamano de parche 2x2 y rejilla de parches 8x8. Resolucion de salida 64x64 RGB; ampliacion opcional a 512x512 por vecino mas cercano. Tokenizador BPE personalizado con longitud maxima de 32 tokens.

## Arquitectura y entrenamiento

El modelo emplea un Transformer autoregresivo personalizado con GQDA (Grouped Query Dual-Attention), que reduce el numero de cabezas key-value (2 frente a 6 cabezas de query) para mantener el modelo compacto. Incorpora RoPE-2D para codificar informacion posicional espacial de los tokens de imagen, embeddings factorizados de rango 64 con weight tying respecto a la cabeza de salida, una KV-cache estatica para acelerar la inferencia autoregresiva y muestreo Gumbel-Max fusionado para la generacion de tokens.

Los datos de entrenamiento proceden exclusivamente del dataset `m1guelpf/nouns` (49.859 muestras). La card no informa del numero total de tokens de entrenamiento, de la composicion detallada del dataset ni de si se aplicaron tecnicas de alineacion como RLHF o DPO. La imagen latente se decodifica con un VQ-VAE tomado de `CompVis/ldm-super-resolution-4x-openimages` (subcarpeta `vqvae`).

## Capacidades

- Generacion de imagenes de pixel-art de 64x64 RGB a partir de prompts textuales breves (hasta 32 tokens).
- Generacion autoregresiva sobre 64 parches de imagen derivados de una rejilla latente 16x16.
- Ampliacion opcional a 512x512 mediante interpolacion por vecino mas cercano.
- Soporte de prompts en ingles, con ejemplos mostrados como combinaciones de objeto y color (gato rojo, robot azul, corona amarilla, pizza morada).
- Carga mediante `transformers` con `trust_remote_code=True`, requiriendo inicializacion adicional (`tie_weights()` y `rebuild_buffers()`).
- No dispone de soporte de tool calling, agentes, modo thinking, vision de entrada ni audio segun la informacion disponible.

## Casos de uso

- Generacion de sprites para videojuegos retro: el modelo produce imagenes de 64x64 listas para usar como sprites de personajes, ampliables a 512x512 sin perder el aspecto pixelado.
- Prototipado rapido de assets en proyectos indie: con 3,27 M de parametros puede ejecutarse en una GPU de consumo o incluso en CPU, lo que agiliza iteraciones de diseno.
- Educacion e investigacion en arquitecturas personalizadas: sirve como caso de estudio reproducible de GQDA, RoPE-2D y weight tying en modelos de generacion de imagenes.
- Generacion de avatares o iconos pixelados en aplicaciones web: la resolucion de 64x64 es adecuada para avatares y faviconos.
- Experimentacion con datasets pequenos: su entrenamiento sobre 49.859 muestras ejemplifica como ajustar un generador texto-imagen con recursos limitados.
- Demostraciones de inferencia autoregresiva con KV-cache estatica: util para comparar tecnicas de muestreo (Gumbel-Max) y decodificacion en entornos docentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye imagenes de ejemplo, pero advierte explicitamente de que no constituyen una evaluacion estandarizada de la calidad de generacion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa dado el tamano de 3,27 M de parametros, mas la memoria del decodificador VQ-VAE de `CompVis/ldm-super-resolution-4x-openimages`.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM es suficiente; no requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer, e incluso es viable en CPU.
- Opciones de despliegue: carga via `transformers` con `trust_remote_code=True` y llamadas `model.tie_weights()` y `model.rebuild_buffers()`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI debido a la arquitectura personalizada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion; no obstante, por tamano y tarea cabria compararlo con generadores de pixel-art de bajo parametraje, aunque no se dispone de datos verificables para una comparativa cuantitativa.

## Limitaciones y advertencias

- Vocabulario y entrenamiento limitados al dataset `m1guelpf/nouns`, por lo que la variedad de objetos y estilos generados sera reducida.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Ventana de contexto muy corta (32 tokens de texto), lo que restringe la complejidad de los prompts.
- Resolucion nativa de 64x64; la ampliacion a 512x512 es una interpolacion por vecino mas cercano, no un aumento de detalle real.
- Riesgo de alucinacion y artefactos en objetos fuera de la distribucion de entrenamiento, al tratarse de un modelo de muy pocos parametros.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y los creditos correspondientes.
- Requiere `trust_remote_code=True` y ejecutar `tie_weights()` y `rebuild_buffers()` tras la carga; omitir estos pasos puede producir resultados incorrectos.
- No hay datos publicados de benchmarks ni evaluaciones cuantitativas de calidad.
- El modelo depende de un checkpoint externo (`CompVis/ldm-super-resolution-4x-openimages`) para el decodificador VQ-VAE, cuyas condiciones de uso deben revisarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wrspatii/rupastra-3M
- Perfil del autor en Hugging Face: https://hf.co/wrspatii
- Sitio web: https://wrspati.ai.id
- Dataset de entrenamiento: https://huggingface.co/datasets/m1guelpf/nouns
- Decodificador VQ-VAE: https://huggingface.co/CompVis/ldm-super-resolution-4x-openimages
- Repositorio de recursos del autor: https://raw.githubusercontent.com/wrspatii/wrspatii/refs/heads/main/wrspati.svg
