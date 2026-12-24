# ThalisAI/solstice-samus-lora

## Resumen

Solstice Samus LoRA v2 es un adaptador LoRA para generacion de pixel art de 32x32 pixeles que introduce al personaje Samus Aran (de la saga Metroid) en el modelo base ThalisAI/solstice-62m-pixel-art. Lo desarrolla ThalisAI y se distribuye como un unico archivo safetensors que se carga sobre el modelo base de 62 millones de parametros, sin necesidad de reentrenar.

El adaptador cubre cuatro variantes de vestuario del personaje (Power Suit, Gravity Suit, Zero Suit y un atuendo casual de camiseta y pantalon corto) y funciona tanto en el modo Regular como en el modo Turbo del modelo base. Su utilidad practica reside en la generacion de sprites y retratos coherentes de un personaje concreto con prompts en lenguaje natural, algo relevante para proyectos de videojuegos independientes, prototipado rapido de assets y experimentacion con modelos de difusion pequenos.

El modelo se publico el 16 de diciembre de 2026 y se actualizo el 19 de diciembre de 2026. El repositorio tiene un tamano de 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion text-to-image Solstice 62M |
| Parametros totales | No disponible (el adaptador tiene rango y alpha 16 en capas de atencion y MLP; no se especifica el numero total de parametros del adaptador) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo text-to-image; no hay ventana de contexto de texto) |
| Tipos de cuantizacion | Pesos en fp32 y bf16 (archivos `samus.safetensors` y `samus.bf16.safetensors`) |
| Idiomas soportados | No disponible (los prompts de la model card estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 16 aplicado a las capas de atencion y MLP del modelo base Solstice 62M, un modelo de difusion text-to-image de 62 millones de parametros especializado en pixel art. El entrenamiento se realizo durante 1.000 de los 2.000 pasos previstos, con un 50% de preservacion de conocimiento previo (prior preservation) para reducir el olvido catastrophic.

Los datos de entrenamiento consistieron en 198 sprites sinteticos generados con Krea 2: 174 sprites de entrenamiento (incluidos 48 retratos) y 24 reservados para validacion. La perdida de validacion descendio de 0.1782 a 0.1162. Sobre 256 sprites ordinarios sin el nombre del personaje, la perdida cambio un +3.84% respecto al modelo base, metrica que el autor indica que mide deriva y no parecido.

## Capacidades

- Generacion de sprites pixel art de 32x32 pixeles de Samus Aran en cuatro vestuarios: Power Suit, Gravity Suit, Zero Suit y atuendo casual.
- Generacion de cuerpos completos y retratos de cabeza y hombros.
- Control de proporciones mediante modificadores de prompt (`game proportions`, `film proportions`) o sin ellos para retratos.
- Control de vista y pose (por ejemplo, vista frontal, vista de tres cuartos, vista trasera).
- Compatibilidad con los modos Regular y Turbo del modelo base.
- Funcionamiento con prompts en ingles y nombre del personaje en primer lugar.
- No dispone de tool calling, function calling, soporte de agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues documentadas ni de vision o audio (es un modelo text-to-image).
- Ajuste de fuerza del adaptador (strength), con valor recomendado de inicio 1.0.

## Casos de uso

- Prototipado de sprites para videojuegos independientes: el LoRA genera sprites de 32x32 de Samus en los cuatro vestuarios, lo que permite poblar rapidamente hojas de sprites de prueba durante el desarrollo de un juego de accion en 2D.
- Creacion de retratos para dialogos o fichas de personaje: con prompts de tipo retrato y vista de tres cuartos se obtienen cabezas y hombros consistentes para menus o pantallas de seleccion.
- Generacion de assets de referencia para artistas: el adaptador sirve como base visual para ilustradores que necesitan propuestas rapidas de pose, proporcion y vestuario antes de pintar el sprite final.
- Experimentacion con modelos de difusion pequenos: al ejecutarse sobre un modelo base de 62 millones de parametros, es adecuado para pruebas de investigacion sobre LoRA, preservacion previa y deriva de adaptadores en entornos con VRAM limitada.
- Creacion de hojas de comparacion de vestuarios: los prompts de la model card permiten generar columnas de un mismo vestuario en varias vistas (frontal, trasera, retrato), utiles para documentacion o catalogos de assets.
- Demostraciones y articulos tecnicos: el modelo sirve para ilustrar casos de personalizacion de modelos text-to-image con LoRA y evaluacion de deriva frente al modelo base.
- Generacion de contenido de fans y prototipos no comerciales: con las advertencias legales correspondientes, permite crear ilustraciones derivadas del personaje para proyectos personales o educativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos cuantitativos aportados por el autor son de entrenamiento: perdida de validacion de 0.1782 a 0.1162 en 1.000 pasos, y un cambio de perdida de +3.84% sobre 256 sprites sin el nombre del personaje respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Al tratarse de un modelo base de 62 millones de parametros con adaptador LoRA, el consumo es bajo en comparacion con modelos de difusion de miles de millones de parametros, pero el autor no publica cifras.
- GPU recomendadas: no disponible; el autor no especifica GPU concretas.
- Compatibilidad con GPU de consumo: no disponible de forma explicita, aunque el tamano reducido del modelo base y del adaptador (fp32 o bf16, con version bf16 de la mitad de tamano) sugiere que puede ejecutarse en GPU de consumo; no hay cifras confirmadas.
- Opciones de despliegue: nodo LoRA en Pixel Art Nodes para ComfyUI; script `generate.py` del repositorio del modelo base con el parametro `--lora`; carga directa de `samus.safetensors` (fp32) o `samus.bf16.safetensors` (bf16).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (LoRA de personaje para pixel art de 32x32 sobre un modelo base de 62 millones de parametros) en la informacion disponible.

## Limitaciones y advertencias

- Samus Aran es un personaje de Metroid propiedad de Nintendo. El repositorio no esta afiliado ni respaldado por Nintendo, y la licencia Apache 2.0 sobre los pesos del adaptador no otorga derechos sobre el personaje, el nombre ni la imagen. Es imprescindible revisar las normas aplicables, especialmente para uso comercial.
- Todos los sprites de entrenamiento fueron imagenes sinteticas generadas para esta ejecucion; no se incluyen fotogramas de juego ni imagenes protegidas.
- El entrenamiento se detuvo en el paso 1.000 de 2.000, por lo que el adaptador no esta completamente entrenado respecto a la configuracion prevista.
- El LoRA puede introducir deriva sobre prompts no relacionados: el autor mide un +3.84% de cambio de perdida en 256 sprites sin el nombre del personaje, lo que indica que el adaptador no es neutral fuera de su dominio.
- El personaje ocupa 32 pixeles de ancho, lo que limita el detalle de rasgos como las hombreras o el visor; el propio autor advierte de esta restriccion.
- Los prompts deben incluir el nombre `Samus Aran` al principio para activar el adaptador; sin el, el comportamiento se acerca al del modelo base.
- No hay datos sobre sesgos, riesgo de alucinacion en el sentido textual ni limitaciones de idioma documentadas; los prompts de ejemplo estan en ingles.
- Las licencias de Krea 2 y del LoRA de pixel art (Krea-2-Pixel-Art-LoRAs) se aplican por separado a esas herramientas.
- No se han publicado benchmarks de calidad de imagen ni metricas de parecido del personaje.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-samus-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=samus
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de pixel art para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRAs de pixel art de Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Pesos fp32: https://huggingface.co/ThalisAI/solstice-samus-aran-lora/resolve/main/samus.safetensors
- Pesos bf16: https://huggingface.co/ThalisAI/solstice-samus-aran-lora/resolve/main/samus.bf16.safetensors
