# ThalisAI/solstice-yor-forger-lora

## Resumen

Solstice Yor Forger LoRA es un adaptador de bajo rango (LoRA) para generacion de imagenes de pixel art en 32x32, desarrollado por ThalisAI sobre su modelo base Solstice 62M Pixel Art. Su proposito es aprender la apariencia del personaje Yor Forger (de Spy x Family) con cinco conjuntos de ropa distintos, tanto en formato de sprite para videojuegos como en retratos de busto.

El adaptador se distribuye en dos ficheros safetensors (fp32 y bf16) y se aplica sobre el modelo base de 62 millones de parametros, que esta orientado a text-to-image en resolucion 32x32. No es un modelo autonomo: requiere cargar el checkpoint base y, ademas, el prefijo de pixel art que anade el script de generacion.

Es relevante ahora por dos motivos: primero, demuestra que un modelo pequeno (62M) puede especializarse en un personaje concreto mediante LoRA con muy poco coste de inferencia; segundo, documenta con detalle el proceso de entrenamiento (rank 16 reducido a rank 6, prior preservation del 50%, perdida de validacion de 0,1407 a 0,0724) y los limites del propio adaptador, lo que facilita evaluar su viabilidad en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo base de text-to-image de 62M de parametros |
| Parametros totales | No disponible (adaptador; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (texto de prompt; longitud maxima no disponible) |
| Tipos de cuantizacion | fp32 y bf16 (ficheros `yor-forger.safetensors` y `yor-forger.bf16.safetensors`) |
| Idiomas soportados | No disponible (los prompts de ejemplo estan en ingles) |
| Licencia | Apache 2.0 (solo sobre los pesos del adaptador) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado sobre las capas de atencion y MLP del modelo base Solstice 62M Pixel Art. En la version 1.0 (etiqueta d62-1224) se entreno con rank y alpha 16 y un 50% de prior preservation: la mitad de los ejemplos eran sprites corrientes dibujados por el modelo base sin el nombre del personaje, para reducir el desplazamiento (drift) sobre prompts no relacionados. Se uso AdamW con tasa de aprendizaje 2e-4 (100 pasos de warmup y despues constante), tamano de lote 16 y aumento de espejo (mirroring) activado. Posteriormente el adaptador se redujo a rank 6 con el comando `reduce` del trainer de publicacion.

Los datos de entrenamiento fueron sprites sinteticos generados con Krea 2, con aproximadamente un octavo reservado para validacion. El entrenamiento completo fueron 5.000 pasos (el ultimo checkpoint, seleccionado visualmente sobre hojas de semilla fija). La perdida de validacion bajo de 0,1407 a 0,0724, el minimo del run. Sobre sprites corrientes no vistos y dibujados por el modelo base sin el nombre del personaje, la perdida cambio un +0,1% respecto al base; segun el autor, esto mide drift y no parecido con el personaje. Existe tambien una version beta (d62-1211) entrenada 2.000 pasos.

## Capacidades

- Generacion text-to-image de sprites y retratos en pixel art a 32x32.
- Especializacion en un unico personaje (Yor Forger) con cinco conjuntos de ropa definidos en el prompt: vestido de noche negro con rosas doradas, jersey rojo, rebeca crema con falda verde, vestido de coctel burdeos y vestido lencero negro.
- Control de proporciones mediante palabras clave: `game proportions` (cabeza mas grande, cuerpo mas corto), `film proportions` (figura mas alta) o ninguna para retratos.
- Control de encuadre y angulo: cuerpo completo, retrato de cabeza y hombros, vista frontal, tres cuartos, lateral, de espaldas.
- Funciona con las variantes Regular (normal) y Turbo del modelo base; fuerza recomendada de partida 1.0.
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No dispone de capacidades de razonamiento, codigo, matematicas, vision, tool calling ni agentes; es exclusivamente un generador de imagenes.

## Casos de uso

- Generacion de sprites para videojuegos 2D: el adaptador produce sprites de 32x32 del personaje en cinco atuendos y varias vistas (frontal, lateral, trasera, tres cuartos), aprovechables como base para hojas de personaje de juegos indie.
- Retratos para dialogos de videojuego: con el encuadre `head-and-shoulders portrait` se obtienen retratos consistentes del mismo personaje para cajas de dialogo, reutilizando el mismo conjunto de ropa que el sprite.
- Prototipado rapido de personajes: al entrenarse sobre un modelo de 62M, la inferencia es muy barata y permite iterar variaciones de vestuario en segundos sobre GPU de consumo.
- Demostracion de LoRA en un modelo pequeno: sirve como caso de estudio para investigar adaptadores de bajo rango en modelos de difusion compactos y medir drift con prior preservation.
- Exploracion de prompts y embeddings: los atlas enlazados por el autor (LoRA Atlas y Embedding Atlas) permiten inspeccionar pesos y embeddings del adaptador para analisis comparativo.
- Generacion de variantes de vestuario bajo demanda: cambiando la descripcion de la ropa en el prompt se obtienen combinaciones (por ejemplo, jersey rojo o rebeca crema) manteniendo la identidad del personaje, util en catalogos o pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor si reporta metricas de entrenamiento:

| Metrica | Valor |
|---|---|
| Pasos de entrenamiento (v1.0) | 5.000 |
| Perdida de validacion (inicio -> fin) | 0,1407 -> 0,0724 |
| Cambio de perdida en sprites corrientes no vistos | +0,1% frente al base |
| Rank final del adaptador | 6 (desde 16) |
| Prior preservation | 50% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un modelo base de 62M de parametros con un LoRA de rank 6, cabe esperar un consumo bajo, pero no se da una cifra concreta.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no se especifica, aunque el tamano del modelo base (62M) sugiere que es viable en tarjetas de consumo; el dato no esta confirmado.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base y nodo LoRA de Pixel Art Nodes para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA de pixel art para personajes sobre modelos de difusion compactos).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no se documenta; en texto de prompts, el modelo puede mezclar atributos del personaje con prompts no relacionados si no se incluye el nombre del personaje (el propio autor indica que sin el nombre, el vestido negro con rosas doradas recoge el pelo oscuro y la falda con forro rojo).
- Limitaciones de contexto o idioma: los ejemplos y la documentacion usan prompts en ingles; no se especifican idiomas soportados.
- Restricciones de licencia: la licencia Apache 2.0 cubre solo los pesos del adaptador. Yor Forger es un personaje de Spy x Family propiedad de Tatsuya Endo y Shueisha; el repositorio no esta afiliado ni respaldado por ellos, y la licencia no concede derechos sobre el personaje, el nombre ni la apariencia. Debe comprobarse la normativa aplicable, especialmente en uso comercial. Las licencias de Krea 2 y del LoRA de pixel art se aplican por separado.
- Caveats de produccion: es un adaptador supeditado al modelo base Solstice 62M; no es autonomo. En la version 1.0, las vistas laterales con armadura y las poses de tres cuartos caminando con abrigo de invierno pueden girarse hacia el espectador, y desde atras el vestido con rosas doradas muestra la parte frontal bajo la cabeza; el autor recomienda cambiar la semilla si el angulo importa. No se ha verificado el parecido del personaje con metricas objetivas, solo la perdida.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; tamano del repo de 0,0 GB reportado (puede indicar que los pesos no estan realmente subidos o que el calculo es redondeado).

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-yor-forger-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=yor-forger
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio de nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA de pixel art de Krea 2 (referencia de licencia): https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
