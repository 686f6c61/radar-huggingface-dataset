# ThalisAI/solstice-ahri-lora

## Resumen

Solstice Ahri LoRA es un adaptador de bajo rango (LoRA) de rango 16 para el modelo de generacion de imagenes Solstice 62M, un modelo de difusion de 62 millones de parametros especializado en sprites de pixel art de 32x32 pixeles. Lo desarrolla ThalisAI (thalismind) y su proposito es incorporar el personaje Ahri, de League of Legends, al repertorio del modelo base: al incluir la palabra clave `Ahri` en el prompt, el modelo genera el personaje con sus orejas de zorro y colas blancas en el atuendo, pose y vista que se describan.

El adaptador se entrena sobre 182 sprites sinteticos y se publica bajo licencia Apache 2.0, con pesos en formato safetensors (fp32 y bf16). Es relevante porque demuestra un flujo de personalizacion de personajes sobre un modelo de difusion muy pequeno (62M), apto para inferencia en GPU de consumo con menos de 2 GB de VRAM, y porque expone de forma explicita los limites de la licencia respecto a los derechos del personaje representado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image; rango 16 |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible; pesos publicados en fp32 y bf16 |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 para los pesos; derechos del personaje tratados aparte en la seccion "Sources and rights" |
| Formato de pesos | safetensors (`ahri.safetensors` en fp32 y `ahri.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El artefacto es un LoRA de rango 16 que se aplica sobre el modelo base Solstice 62M (release d62-1211, variante Regular), un modelo de difusion text-to-image de 62 millones de parametros orientado a la generacion de sprites de pixel art de 32x32. El adaptador se entrena con 182 sprites sinteticos del personaje, con captions que describen atuendo, encuadre y vista. El LoRA esta ajustado especificamente a los pesos d62-1211; segun la model card, tambien funciona sobre las variantes Turbo, donde el efecto puede ser mas intenso y conviene reducir la fuerza si se sobrepasa.

El texto se codifica con un encoder por defecto que requiere acceso restringido (gated), o bien con Solstice Prism 60M (`prism-60m`), que permite evitar la descarga restringida y ejecutar la inferencia en 1,0 a 1,4 GB de memoria de GPU. La generacion se realiza con `generate.py`, que anade automaticamente el prefijo `pixel art, 32px, ` al prompt. No se dispone de datos sobre el numero de tokens, la composicion del dataset ni el uso de tecnicas como RLHF o DPO, que no aplican a este tipo de adaptador.

## Capacidades

- Generacion text-to-image de sprites de pixel art de 32x32 del personaje Ahri al incluir la palabra clave `Ahri` en el prompt.
- Control de proporciones mediante palabras clave: `game proportions` (cabeza grande y cuerpo corto, estilo sprite clasico) y `film proportions` (figura esbelta con cabeza pequena).
- Soporte de cuatro atuendos entrenados con vocabulario especifico: vestido cruzado rojo y blanco con ribete dorado, chaqueta arcade turquesa con auriculares rosas, chaqueta de escenario negra y dorada de K/DA, y kimono rosa Spirit Blossom con obi rojo.
- Vistas y encuadres: frontal, tres cuartos, lateral y trasera; sprites de cuerpo completo y retratos de cabeza y hombros.
- Acepta atuendos no incluidos en la tabla de entrenamiento, aunque con menor fidelidad.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo de imagen, no de texto).

## Casos de uso

- Generacion de sprites para videojuegos indie: el modelo produce sprites de 32x32 de un personaje concreto en multiples vistas y poses, lo que permite poblar hojas de sprites basicas sin trabajo de pixel art manual.
- Prototipado rapido de personajes: con `game proportions` y `film proportions` se pueden comparar dos estilos de proporcion para el mismo personaje antes de decidir el diseno final.
- Creacion de variantes de vestuario: la tabla de atuendos entrenados permite generar el mismo personaje con cuatro conjuntos de ropa distintos manteniendo la identidad visual.
- Retratos y avatares: los retratos de cabeza y hombros (sin palabra clave de proporcion) sirven para avatares o iconos de perfil en pixel art.
- Pruebas de concepto de pipelines de difusion: al requerir menos de 2 GB de VRAM, el modelo y el LoRA son utiles para validar flujos de entrenamiento e inferencia de LoRA en entornos con GPU de consumo.
- Integracion en ComfyUI: mediante el nodo LoRA de Pixel Art Nodes se puede encadenar la generacion dentro de un flujo de trabajo visual con otros nodos de postprocesado.
- Educacion y experimentacion: el caso ilustra como un adaptador de rango 16 sobre un modelo de 62M modifica el comportamiento de un modelo de difusion con un dataset pequeno de 182 imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye comparativas visuales cualitativas (el modelo base con los mismos prompts y semillas no dibuja el personaje; el LoRA a fuerza 1.0 si lo hace), pero no cifras de FID, CLIP score ni metricas similares.

## Requisitos de hardware

- VRAM estimada: 1,0 a 1,4 GB de GPU si se usa el encoder de texto Solstice Prism 60M (`--text-encoder prism-60m`); el encoder por defecto es de acceso restringido y su requisito de memoria no esta detallado.
- GPU recomendadas: cualquier GPU con al menos 1,4 GB de VRAM; el modelo base de 62M es lo bastante pequeno para GPU de consumo.
- Cabe en GPU de consumo: si, incluidas GPUs de gama baja con 2 GB o mas de VRAM.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base; nodo LoRA de Pixel Art Nodes para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Ahri LoRA (este) | Adaptador LoRA rango 16 sobre base de 62M | No disponible | No disponible (solo comparativa visual) | Apache 2.0 (pesos) | Hugging Face |
| Solstice 62M (modelo base) | 62M | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Otros LoRA de personajes para Solstice 62M | Adaptadores LoRA | No disponible | No disponible | No disponible | Listados en el LoRA Atlas y en Hugging Face |

No se dispone de datos de modelos comparables de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de derechos de propiedad intelectual: el personaje Ahri pertenece a Riot Games; la licencia Apache 2.0 cubre los pesos, pero la model card remite a la seccion "Sources and rights" para los derechos del personaje. El uso comercial del personaje puede requerir autorizacion adicional.
- El LoRA esta ajustado solo a los pesos d62-1211; no funciona con otras versiones del modelo base.
- En las variantes Turbo el efecto puede ser mas fuerte de lo deseado y requiere reducir la fuerza del adaptador.
- Los prompts sin la palabra clave `Ahri` pueden derivar hacia el personaje (por ejemplo, el atuendo descrito sin el nombre gana pelo marron y una copia mas cercana del vestido), lo que indica fuga de identidad del LoRA.
- La direccion y la pose varian segun la semilla; no hay control determinista sobre la orientacion exacta.
- Los retratos de cabeza y hombros se entrenaron sin palabra clave de proporcion; incluirla en un retrato puede degradar el resultado.
- Los atuendos fuera de la tabla de entrenamiento funcionan, pero con menor fidelidad.
- No hay datos sobre sesgos, alucinacion (concepto propio de modelos de texto) ni metricas cuantitativas de calidad.
- El encoder de texto por defecto es de acceso restringido; en entornos sin acceso hay que usar Solstice Prism 60M.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-ahri-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Encoder Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=ahri
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
