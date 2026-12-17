# ThalisAI/solstice-samus-aran-lora

## Resumen

Solstice Samus Aran LoRA es un adaptador LoRA de rango 16 para generacion de sprites y retratos pixel-art de 32x32 del personaje Samus Aran (Metroid), entrenado sobre el modelo base ThalisAI/solstice-62m-pixel-art, un text-to-image de 62 millones de parametros. Lo publica ThalisAI y se distribuye en formato safetensors con licencia Apache 2.0 sobre los pesos del adaptador.

El adaptador resuelve un problema muy acotado: fijar la identidad visual de un personaje concreto (cuatro atuendos: Power Suit, Gravity Suit, Zero Suit y un atuendo casual) manteniendo coherencia en sprites de cuerpo completo y retratos, con proporciones de videojuego o de pelicula. Es relevante porque demuestra el uso de LoRA sobre modelos de difusion muy pequenos (62M) entrenados para pixel-art, lo que permite inferencia en hardware modesto y flujos de generacion de assets para videojuegos independientes.

El entrenamiento se hizo con 198 sprites sinteticos generados con Krea 2 (174 de entrenamiento, incluidos 48 retratos, y 24 reservados para validacion), con preservacion de conocimiento previo al 50% y un checkpoint intermedio (paso 1.000 de 2.000).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Solstice 62M |
| Parametros totales | No disponible (adaptador LoRA de rango 16 sobre modelo base de 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image) |
| Tipos de cuantizacion | No disponible; pesos en fp32 y bf16 |
| Idiomas soportados | No disponible (prompts en ingles en los ejemplos) |
| Licencia | Apache 2.0 (pesos del adaptador) |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango y alpha 16 aplicado a las capas de atencion y MLP del modelo base Solstice 62M, un text-to-image de 62 millones de parametros orientado a pixel-art. No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de backbone de difusion, scheduler, VAE, etc.).

El entrenamiento uso 198 sprites sinteticos generados con Krea 2: 174 para entrenamiento (48 de ellos retratos) y 24 reservados. Se aplico preservacion de conocimiento previo al 50% para reducir el olvido de capacidades del modelo base. El adaptador se detuvo en el paso 1.000 de 2.000; la perdida de validacion paso de 0,1782 a 0,1162. Sobre 256 sprites ordinarios sin el nombre del personaje, la perdida cambio un +3,84% respecto al base, metrica que el autor presenta como medida de deriva y no de parecido. El adaptador funciona tanto en modo Regular como en modo Turbo del modelo base, con fuerza recomendada de 1.0.

## Capacidades

- Generacion text-to-image de sprites pixel-art de 32x32 centrados en Samus Aran.
- Cuatro atuendos controlables mediante prompt: Power Suit, Gravity Suit, Zero Suit y atuendo casual (crop top y shorts).
- Control de proporciones mediante etiquetas de prompt: `game proportions` (cabeza mas grande, cuerpo mas corto), `film proportions` (figura mas alta) y sin etiqueta para retratos.
- Vistas controlables: cuerpo completo de pie, vista frontal, vista trasera, retrato de cabeza y hombros, vista de tres cuartos.
- No dispone de tool calling, soporte de agentes, razonamiento multi-paso ni capacidades multilingues documentadas.
- No se documentan capacidades de vision, audio ni modo de razonamiento.

## Casos de uso

- Generacion de sprites para videojuegos independientes: el adaptador produce sprites de 32x32 consistentes del personaje en cuatro atuendos y varias vistas, utiles como base para hojas de sprites de prototipos.
- Creacion de retratos para dialogos o interfaces: el modo retrato (cabeza y hombros, vista de tres cuartos) permite generar avatares coherentes con el sprite de cuerpo completo.
- Prototipado rapido de assets en pipelines de pixel-art: al ser un modelo base de 62M con un LoRA de rango 16, la generacion es ligera y encaja en flujos de iteracion rapida con ComfyUI mediante Pixel Art Nodes.
- Comparacion de atuendos y vistas para direccion de arte: los prompts documentados permiten generar una misma pose en los cuatro atuendos para evaluar coherencia visual antes de producir assets finales.
- Experimentacion academica con LoRA sobre modelos de difusion pequenos: el paquete incluye configuracion de entrenamiento y datos de deriva, lo que facilita reproducir o comparar tecnicas de preservacion de conocimiento previo.
- Generacion de material de referencia para artistas: los sprites sinteticos sirven como guia de proporciones y paleta para pixel-art manual.
- Pruebas de control de personaje en prompts: el adaptador esta disenado para colocar `Samus Aran` al inicio del prompt, lo que permite estudiar como un LoRA de rango 16 fija una identidad concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de entrenamiento: perdida de validacion de 0,1782 a 0,1162 en el paso 1.000 de 2.000 y un cambio de perdida de +3,84% sobre 256 sprites sin el nombre del personaje respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 62M de parametros y el adaptador es un LoRA de rango 16, por lo que la huella es muy reducida y cabe en GPUs consumer.
- GPU recomendadas: no se especifican; por tamano del modelo base, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia ser suficiente, aunque no hay datos oficiales.
- Cabe en GPU consumer: si, por el tamano del modelo base (62M) y del adaptador; no se detallan modelos concretos.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base con el flag `--lora`; nodo LoRA de Pixel Art Nodes para ComfyUI. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un text-to-image).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Samus Aran LoRA | LoRA text-to-image pixel-art | Adaptador rango 16 sobre base de 62M | No aplica | Apache 2.0 (adaptador) | Hugging Face |
| Solstice 62M pixel-art (base) | Text-to-image pixel-art | 62M | No aplica | No disponible en la informacion | Hugging Face |
| Krea 2 Pixel Art LoRAs | LoRA text-to-image pixel-art | No disponible | No aplica | No disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Samus Aran es un personaje de Metroid propiedad de Nintendo; el repositorio no esta afiliado ni respaldado por Nintendo y la licencia Apache 2.0 del adaptador no otorga derechos sobre el personaje, el nombre ni la imagen. Revisar las normas aplicables antes de cualquier uso comercial.
- El adaptador se entreno con imagenes sinteticas generadas por Krea 2; las licencias de Krea 2 y del pixel-art LoRA de ThalisAI aplican por separado a esas herramientas.
- El checkpoint publicado corresponde al paso 1.000 de 2.000, por lo que el entrenamiento no esta completado.
- La metrica de deriva (+3,84% en sprites sin el nombre) mide olvido del modelo base, no calidad ni parecido del personaje.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluacion cualitativa independiente.
- El modelo esta especializado en un unico personaje y en resolucion 32x32; no es adecuado para generacion general de imagenes.
- Los prompts de ejemplo estan en ingles; no se documenta soporte multilingue.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion de la comunidad.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/ThalisAI/solstice-samus-aran-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Pesos fp32: https://huggingface.co/ThalisAI/solstice-samus-aran-lora/resolve/main/samus.safetensors
- Pesos bf16: https://huggingface.co/ThalisAI/solstice-samus-aran-lora/resolve/main/samus.bf16.safetensors
- Configuracion de entrenamiento: train-config.json (en el repositorio del adaptador)
- Prompts de ejemplo: prompts.txt (en el repositorio del adaptador)
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=samus
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Krea 2 Pixel Art LoRAs: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
