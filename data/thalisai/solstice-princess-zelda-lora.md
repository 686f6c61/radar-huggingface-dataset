# ThalisAI/solstice-princess-zelda-lora

## Resumen
Solstice Princess Zelda LoRA es un adaptador LoRA de bajo rango para generacion de imagenes en pixel art, desarrollado por ThalisAI y entrenado sobre el modelo base ThalisAI/solstice-62m-pixel-art. Su funcion es incorporar el personaje de la princesa Zelda con multiples vestimentas y vistas (cuerpo completo y retrato) en un modelo de difusion de 62 millones de parametros orientado a sprites de 32x32 pixeles.

El adaptador se publica en formato safetensors con licencia Apache 2.0 y un tamano de repositorio de aproximadamente 0,1 GB, lo que refleja su naturaleza ligera. Es relevante porque demuestra un flujo de personalizacion de personajes sobre un modelo pequeno y abierto, compatible con variantes Regular y Turbo del modelo base y con tres codificadores de texto distintos (Prism 60M, Prism 140M y T5Gemma 2B).

La ficha se centra en el adaptador, no en el modelo base: los datos de arquitectura y entrenamiento del modelo subyacente solo se detallan en la medida en que la informacion disponible los menciona.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base de difusion para texto-a-imagen; rango y alpha 16 en capas de atencion y MLP, incluyendo dos bloques de pixeles de 32x32 |
| Parametros totales | no disponible (adaptador de ~0,1 GB en repositorio; modelo base de 62M de parametros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | pesos publicados en fp32 y bf16; no se documentan cuantizaciones adicionales |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (princess-zelda.safetensors en fp32 y princess-zelda.bf16.safetensors en bf16) |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango y alpha 16 aplicado sobre las capas de atencion y MLP del modelo base, incluyendo los dos bloques de pixeles de 32x32 (configuracion denominada all+pix). Se entrena con preservacion previa del 50%, es decir, la mitad de los ejemplos son sprites ordinarios generados por el modelo base sin el nombre del personaje, lo que reduce el desplazamiento de comportamiento en prompts no relacionados. El optimizador es AdamW con tasa de aprendizaje 2e-4, 100 pasos de calentamiento y decaimiento constante, tamano de lote 16 y volteo especular activado.

Los datos de entrenamiento de la version 1.0 (d62-1224) son sprites sinteticos de Krea 2, de cuerpo completo y retratos, con aproximadamente un 10% reservado para validacion. Cada pie de foto de entrenamiento se codifica con uno de tres codificadores de texto elegidos aleatoriamente: T5Gemma 2B para la mitad de las filas, Prism 60M para una cuarta parte y Prism 140M para la otra cuarta parte. El checkpoint publicado corresponde al paso 5.000 de 5.000, con perdida de validacion que pasa de 0,1629 a 0,0864 (minimo de 0,0857 en el paso 4.250). Sobre 156 sprites ordinarios retenidos generados por el modelo base, la perdida cambio un +1,4% frente al base, lo que mide deriva y no parecido. La version beta (d62-1211) se entrenó hasta el paso 5.000 de 10.0xx, aunque el dato queda truncado en la informacion disponible.

## Capacidades
- Generacion de sprites de pixel art de 32x32 pixeles del personaje Princess Zelda en cuerpo completo y en retrato.
- Soporte de seis vestimentas: tunica azul y mallas negras, vestido blanco, capa verde, abrigo azul marino, vestido morado y abrigo de invierno rojo (este ultimo citado en la seccion de vestimentas).
- Control de proporciones mediante las indicaciones "game proportions" y "film proportions", ademas de retratos sin indicacion de proporciones.
- Vistas frontales, traseras y de perfil, con advertencias documentadas sobre la vista trasera en tres cuartos.
- Compatibilidad con el modelo base en variante Regular (normal) y Turbo, y con los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B.
- Funcionamiento con fuerza de LoRA recomendada de 1.0 y el nombre "Princess Zelda" al inicio del prompt.
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa ni otros idiomas.

## Casos de uso
- Generacion de sprites para videojuegos retro: el adaptador produce sprites de 32x32 en vistas frontal, trasera y de perfil, adecuados para motores 2D que necesitan hojas de personaje coherentes con pocos recursos de computo.
- Creacion de retratos para dialogos: los prompts de retrato generan primeros planos del rostro que pueden usarse como avatares en cuadros de dialogo de juegos de rol o aventuras.
- Variantes de vestuario para un mismo personaje: las seis vestimentas permiten generar conjuntos de sprites con identidad consistente para escenas de interior, exterior o clima frio sin reentrenar el modelo.
- Prototipado rapido de personajes en diseno de juegos: al ejecutarse sobre un modelo base de 62M y admitir la variante Turbo de 20 pasos, reduce el coste de iteracion frente a modelos de difusion de mayor tamano.
- Flujos en ComfyUI: la integracion mediante el nodo LoRA de Pixel Art Nodes permite encadenar el adaptador en grafos de generacion por lotes con semillas fijas.
- Validacion de control de deriva en personalizacion: el entrenamiento con preservacion previa del 50% y la medicion de +1,4% de deriva permiten usar el adaptador como referencia para evaluar tecnicas de LoRA en modelos pequenos.
- Experimentacion academica con modelos de difusion pequenos: la compatibilidad con tres codificadores de texto distintos facilita estudiar el efecto del codificador en la fidelidad al personaje.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Solo se reportan metricas de entrenamiento: perdida de validacion de 0,1629 a 0,0864 (minimo 0,0857 en el paso 4.250) y un cambio de +1,4% en la perdida sobre 156 sprites retenidos sin el nombre del personaje frente al modelo base.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; el repositorio de 0,1 GB sugiere que el adaptador cabe holgadamente en GPU de consumo, aunque la VRAM total depende del modelo base de 62M y del codificador de texto usado.
- GPU recomendadas: no disponibles; por el tamano del modelo base (62M) es esperable que funcione en GPU de consumo, sin datos concretos en la informacion proporcionada.
- Opciones de despliegue: script generate.py del repositorio del modelo base, nodo LoRA de Pixel Art Nodes para ComfyUI, y los formatos safetensors fp32/bf16.
- Configuracion por defecto documentada: variante Turbo con 20 pasos y codificador Prism 60M; para maxima calidad, variante Regular con T5Gemma 2B (mas lenta y con descarga restringida del codificador).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se han encontrado modelos comparables en la informacion disponible. El adaptador depende especificamente del modelo base ThalisAI/solstice-62m-pixel-art y no se mencionan alternativas de la misma categoria en la busqueda.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Princess Zelda LoRA | no disponible (base 62M) | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La ficha no documenta sesgos conocidos; al ser un modelo de sprites de un personaje concreto, su uso fuera de ese dominio no esta garantizado.
- Riesgo de alucinacion: no documentado de forma explicita; si se documenta que la vista trasera en tres cuartos puede salir como vista lateral y que el personaje arquero sin nombre puede adquirir el color de pelo de Zelda.
- La cara puede no ser consistente entre generaciones; se recomienda pedir un "bust" con tunica azul para mejorar la consistencia facial.
- Los retratos son primeros planos que recortan el pelo y, a veces, las orejas.
- El color de pelo de Zelda puede contaminar personajes no nombrados, por lo que el adaptador puede afectar a prompts no relacionados; el entrenamiento incluye preservacion previa del 50% para mitigar esto, con una deriva medida del +1,4%.
- La licencia Apache 2.0 permite uso comercial segun el texto de la licencia, aunque no se detallan restricciones adicionales.
- El modelo base tiene 62M de parametros y genera sprites de 32x32, por lo que la resolucion y el detalle estan limitados por diseno.
- Para calidad maxima se requiere el codificador T5Gemma 2B, cuya descarga esta restringida.
- El dato de pasos de la version beta aparece truncado en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/ThalisAI/solstice-princess-zelda-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=princess-zelda
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodo LoRA para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
