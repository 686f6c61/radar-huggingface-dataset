# ThalisAI/solstice-judy-alvarez-lora

## Resumen

Solstice Judy Alvarez LoRA es un adaptador LoRA de bajo rango para generacion de pixel art en text-to-image, desarrollado por ThalisAI. Se entrena sobre el modelo base propio ThalisAI/solstice-62m-pixel-art, un generador de sprites de 62 millones de parametros, y permite renderizar al personaje Judy Alvarez (de Cyberpunk 2077) en resoluciones de 32x32 pixeles, tanto en formato sprite de cuerpo completo como en retrato.

El adaptador funciona con las variantes Regular (normal) y Turbo del modelo base, y se distribuye en dos formatos: fp32 y bf16. El entrenamiento se realizo con imagenes sinteticas generadas mediante Krea 2, el LoRA de pixel art de ThalisAI y adaptadores de personaje de la comunidad, con un 50% de preservacion previa (prior preservation) para limitar la deriva en prompts no relacionados.

Es relevante porque se publica como adaptador autonomo sin pesos fusionados, con configuracion de entrenamiento y registros de validacion verificables, y porque da soporte a un personaje concreto con seis conjuntos de ropa, varias poses y vistas, todo en 32x32 pixeles, algo poco habitual en el ecosistema de modelos generativos tan pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de bajo rango sobre el modelo base ThalisAI/solstice-62m-pixel-art (rank 8 tras reduccion; entrenado a rank y alpha 16) |
| Parametros totales | No disponible (solo pesos del adaptador LoRA; el modelo base tiene 62M de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de texto a imagen) |
| Tipos de cuantizacion | fp32 y bf16 (dos ficheros safetensors) |
| Idiomas soportados | No disponible (pipelines textuales en ingles segun los prompts de ejemplo) |
| Licencia | Apache 2.0 (sobre los pesos del adaptador) |
| Formato de pesos | safetensors (`judy-alvarez.safetensors` fp32 y `judy-alvarez.bf16.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango aplicado sobre las capas de atencion (attention) y MLP del modelo base, incluyendo los dos bloques de pixeles de 32x32 (`all+pix`). Se entrenado a rank y alpha 16 y posteriormente reducido a rank 8 con el comando `reduce` del trainer de publicacion. La clave de trigger es el texto `Judy Alvarez`, preferentemente al inicio del prompt. El modelo base añade automaticamente un prefijo de pixel art; los prompts de control `game proportions` y `film proportions` ajustan la proporcion de la figura, y ambos se omiten para retratos.

Los datos de entrenamiento son imagenes sinteticas: sprites de cuerpo completo y retratos generados con Krea 2, el LoRA de pixel art de ThalisAI y adaptadores de personaje de la comunidad, sin fusionar estos pesos en el LoRA publicado. Aproximadamente un 10% se reservo para validacion. El entrenamiento uso AdamW a 2e-4 (100 pasos de warmup y luego tasa constante), batch de 16, espejado (mirroring) activado y 50% de preservacion previa con sprites ordinarios del modelo base sin el nombre. Se ejecutaron 5000 de 5000 pasos; la perdida de validacion paso de 0.1638 a 0.1024 (minimo de 0.1021 en el paso 3500). Sobre 156 sprites ordinarios retenidos y generados por el base 1.0, la perdida cambio un +0.3% respecto al base, lo que mide deriva y no fidelidad de semejanza. Existe una version beta `d62-1211` en el paso 3750 de 10000.

## Capacidades

- Generacion de pixel art de 32x32 pixeles: sprites de cuerpo completo y retratos.
- Renderizado del personaje Judy Alvarez a partir de una clave textual (`Judy Alvarez`).
- Seis conjuntos de ropa definidos: camiseta blanca y mono negro, chaleco negro y pantalon oscuro, chaqueta bomber turquesa y vaqueros grises, sudadera morada y pantalon corto negro, minivestido de cuero negro y bikini azul de dos piezas.
- Control de proporciones mediante `game proportions` (cabeza mas grande y cuerpo mas corto) y `film proportions` (figura mas alta); ninguno para retratos.
- Diferentes vistas y poses: frontal, de lado mirando a izquierda, de pie, cuerpo completo.
- Prompt de retrato para busto (no un recorte ajustado de la cara) y una variante con camiseta blanca y sonrisa.
- Objetos accesorios en el prompt: tableta en la mano (mejor a la altura de la cintura) y cambio de vestuario manteniendo la semilla.
- Compatible tanto con la variante Regular como con Turbo del modelo base, con intensidad recomendada de 1.0.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento (el pipeline es `text-to-image`).

## Casos de uso

- Generacion de hojas de sprites para videojuegos retro: con prompts y semillas fijas (por ejemplo `seed 0` y `seed 1`), el modelo produce sprites de 32x32 de cuerpo completo en vista frontal, de pie, para poblar un atlas de texturas sin trabajo manual de pixel art.
- Retratos de personaje para dialogos y menus: el prompt de retrato (`Judy Alvarez, white tank top, smiling, portrait, front view, facing the viewer`) devuelve un busto util como avatar de 32x32 en pantallas de conversacion.
- Variantes de vestuario para un mismo personaje: la tabla de seis conjuntos permite generar el mismo personaje en chaqueta bomber, sudadera, vestido, bikini o mono con cambios minimos de prompt, util para hojas de personaje o enemigos.
- Consistencia visual controlada por semilla: al fijar la semilla y cambiar solo la ropa o la pose (el ejemplo de la tableta y la chaqueta de la lado), se generan variaciones coherentes en color de pelo (franja rosa y verde) y proporciones.
- Prototipado rapido en ComfyUI: mediante el nodo LoRA de Pixel Art Nodes, el flujo permite iterar en un grafo antes de exportar sprites finales o comparar con la variante Turbo para generacion mas rapida.
- Probar deriva en modelos base: el repositorio publica 156 sprites retenidos y comparaciones con el base sin el nombre para verificar que el LoRA no altera prompts no relacionados; sirve como plantilla de evaluacion para otros adaptadores.
- Generacion de recursos de moda o merchandising artistico con peso reducido: el fichero bf16 y la carga con `generate.py` permiten ejecutar el flujo en maquinas modestas, sin requisitos de GPU de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni metricas FID o CLIP) en la informacion disponible. El autor solo reporta metricas de entrenamiento y validacion sobre el propio conjunto sintetico:

| Metrica | Base | Adaptador | Notas |
|---|---|---|---|
| Perdida de validacion (inicio) | No disponible | 0.1638 | 5000 pasos, d62-1224 |
| Perdida de validacion (final) | No disponible | 0.1024 | Minimo 0.1021 en paso 3500 |
| Deriva en 156 sprites ordinarios sin el nombre | Referencia | +0.3% | Medida de deriva, no de semejanza |

## Requisitos de hardware

- El adaptador pesa 0.0 GB segun el repo (ficheros fp32 y bf16); los requisitos reales dependen del modelo base de 62M de parametros.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con un base de 62M de parametros y dos ficheros safetensors es previsible que quepa en GPUs de consumo, pero no se publica una cifra explicita.
- GPU recomendadas: no disponibles; ejecucion documentada via cuaderno del repo base y nodo LoRA de Pixel Art Nodes en ComfyUI.
- Opciones de despliegue: script `generate.py` del checkout del modelo base, con los argumentos `--lora`, `--prompt`, `--seed` y `--output`; la integracion en ComfyUI se hace mediante Pixel Art Nodes (`thalismind/comfyui-pixel-art-nodes`).
- Latencia y throughput: no disponibles.
- Variante Turbo: disponible en el modelo base para reducir el tiempo de generacion, aunque no se publican numeros.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados frente a otros adaptadores de personaje o modelos de pixel art de tamano similar. La unica comparacion incluida en el repositorio es frente del propio modelo base sin el LoRA:

| Aspecto | Solstice Judy Alvarez LoRA | Base Solstice 62M sin LoRA |
|---|---|---|
| Parametros del base | 62M | 62M |
| Contexto | No aplica | No aplica |
| Resolucion | 32x32 | 32x32 |
| Rendimiento | Perdida de validacion 0.1024; deriva +0.3% sobre base | Referencia |
| Licencia | Apache 2.0 (adaptador) | No disponible en la informacion |
| Disponibilidad | Hugging Face, 0 descargas, 0 likes (a fecha del dato) | Repositorio ThalisAI/solstice-62m-pixel-art |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el entrenamiento es sintetico y limitado a un unico personaje con seis conjuntos de ropa.
- Riesgo de alucinacion: el LoRA puede mezclar accesorios o ropa cuando se combinan prompts; el autor asi lo advierte buscando cambios de vestuario con la misma semilla. Las proporciones no se garantizan en todos los prompts (por ejemplo `game proportions` y `film proportions` actuan como control aproximado).
- Limitaciones de resolucion: todas las imagenes son de 32x32; el retrato produce un busto y no un recorte ajustado de cara, y la tableta solo se lee bien a la altura de la cintura.
- Limitaciones de idioma: los prompts documentados estan en ingles; no se declara soporte multilingue.
- Restricciones de licencia: la licencia Apache 2.0 cubre solo los pesos del adaptador. Judy Alvarez es un personaje de Cyberpunk 2077 y el repositorio no esta afiliado ni respaldado por CD PROJEKT RED; la licencia Apache no otorga derechos sobre el personaje, el nombre ni la imagen. Revisar las normas aplicables, especialmente para uso comercial. Las licencias de Krea 2 y del LoRA de pixel art aplican por separado a esas herramientas.
- Caveats de produccion: el repo no contiene fotogramas de juego ni imagenes originales de origen; todo es sintetico. Los resultados dependen de la variante del modelo base (Regular o Turbo) y de la semilla; la version beta `d62-1211` quedo en el paso 3750 de 10000, por lo que no es la version final recomendada.
- Estado del repo: 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-judy-alvarez-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=judy-alvarez
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodo LoRA de ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA de pixel art base usado en la generacion de datos: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
