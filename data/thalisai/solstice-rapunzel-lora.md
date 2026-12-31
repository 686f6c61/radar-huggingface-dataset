# ThalisAI/solstice-rapunzel-lora

## Resumen

Solstice Rapunzel LoRA es un adaptador de bajo rango (LoRA) para generacion de imagenes de pixel art, desarrollado por ThalisAI. Se monta sobre el modelo base ThalisAI/solstice-62m-pixel-art (62 millones de parametros) y anade la capacidad de generar al personaje Rapunzel en sprites de 32x32, retratos y varias vistas (frontal, trasera, de perfil) con seis conjuntos de ropa distintos. El problema que resuelve es la especializacion de un modelo generativo pequeno y abierto en un personaje concreto sin reentrenar el modelo completo: basta cargar un unico archivo safetensors de unos 0,1 GB junto al modelo base.

El adaptador esta entrenado para funcionar con las variantes Regular y Turbo del modelo base y con tres codificadores de texto (Prism 60M, Prism 140M y T5Gemma 2B), lo que facilita su integracion en flujos de trabajo de generacion de assets para videojuegos independientes. Su relevancia actual reside en que demuestra un caso de uso muy concreto —pixel art de personajes consistentes en resolucion minima— sobre un modelo de 62M de parametros que puede ejecutarse en hardware modesto, con licencia Apache 2.0 y pesos en safetensors.

La ficha se publica en diciembre de 2026 con 17 likes y sin descargas registradas en el momento de la consulta, y el repositorio ha sido actualizado el 30 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion text-to-image Solstice 62M |
| Parametros totales | No disponible de forma aislada; el modelo base tiene 62M de parametros. El adaptador se publica con rango y alpha 16 en capas de atencion y MLP |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de generacion de imagen, no de texto) |
| Tipos de cuantizacion | Solo se mencionan pesos en fp32 y bf16 en el adaptador; no se detallan cuantizaciones adicionales |
| Idiomas soportados | No disponibles (los prompts de la model card estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (rapunzel.safetensors en fp32 y rapunzel.bf16.safetensors en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango y alpha 16 aplicado a las capas de atencion y MLP del modelo base Solstice 62M, un modelo text-to-image especializado en pixel art. Se entreno con un 50% de preservacion previa (sprites ordinarios generados por el modelo base de 1.0 sin el nombre del personaje) para evitar que el adaptador altere el comportamiento del modelo en prompts no relacionados. El optimizador fue AdamW con tasa de aprendizaje 2e-4 (100 pasos de calentamiento y luego constante), tamano de lote 16 y aumento de datos por espejo (mirroring) activado.

Los datos de entrenamiento consistieron en sprites sinteticos de Krea 2 (cuerpo completo y retratos) con aproximadamente un octavo reservado para validacion. Cada subtitulo de entrenamiento se codifico con uno de tres codificadores de texto elegidos al azar: T5Gemma 2B para la mitad de las filas, Prism 60M para una cuarta parte y Prism 140M para otra cuarta parte. El entrenamiento alcanzo el paso 5.000 de 5.000; la perdida de validacion paso de 0,1285 a 0,0855 (minimo de 0,0831 en el paso 3.750) y, sobre 156 sprites ordinarios retenidos generados por el modelo base 1.0 sin el nombre, la perdida cambio un +1,4% frente al base (se considera bueno por debajo del 3%). El adaptador se publica en su rango completo de entrenamiento.

## Capacidades

- Generacion de pixel art de 32x32 sprites y retratos del personaje Rapunzel.
- Seis conjuntos de ropa predefinidos (vestido lavanda con mangas abullonadas, blusa blanca con corpiño negro y falda morada, corpiño violeta con falda ciruela y botas marrones, jersey verde con vaqueros, vestido de coctel violeta con tacones dorados, y top rosa con pantalon corto y botas altas).
- Vistas multiples: cuerpo completo frontal, cuerpo completo trasero, film frontal, film trasero y vistas tres cuartos para retratos.
- Control de proporciones: `game proportions` (cabeza grande, cuerpo corto) y `film proportions` (figura mas alta) para ajustar el estilo.
- Funciona con las variantes Regular y Turbo del modelo base, y con los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B.
- Palabra de activacion inicial correspondiente al nombre `Rapunzel` al inicio del prompt.
- No soporta tool calling, agentes ni capacidades multilingues (no son aplicables a su proposito de generacion de imagen).

## Casos de uso

- Generacion de assets de personaje para videojuegos indie: crear sprites de 32x32 consistentes de Rapunzel en las seis vistas necesarias (frontal, trasera, retrato) para integrarlos directamente en motores 2D como Godot o Unity.
- Prototipado rapido de skin packs: generar hojas de personaje en distintos atuendos para probar direccion artistica antes de encargar ilustracion manual.
- Creacion de retratos para dialogos o interfaz: usar los prompts de retrato (p. ej. `lavender neckline, head-and-shoulders portrait, three-quarter view facing left`) para ilustrar cajas de dialogo.
- Generacion de hojas de referencia (turnarounds) para animacion: obtener vistas frontales y traseras con semillas fijas (seed 0 y seed 1) que sirvan de guia para animadores o para tecnicas de sprite sheet.
- Experimentacion con LoRA sobre modelos pequenos: usar este adaptador como ejemplo de entrenamiento de LoRA de rango 16 con preservacion previa del 50% para replicar el metodo en otros personajes.
- Flujos ComfyUI: integrar el nodo LoRA de Pixel Art Nodes en pipelines de generacion por lotes en ComfyUI para producir variantes de un personaje sobre un modelo de 62M en hardware modesto.
- Comparativa de calidad entre codificadores: probar el mismo prompt con Prism 60M, Prism 140M y T5Gemma 2B para evaluar diferencias de fidelidad en pixel art.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento: perdida de validacion de 0,1285 a 0,0855 (minimo 0,0831 en el paso 3.750) y un cambio de +1,4% en la perdida sobre 156 sprites ordinarios retenidos, frente al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base tiene 62M de parametros y el adaptador ocupa aproximadamente 0,1 GB en el repositorio, por lo que se espera un consumo bajo (por debajo de 4 GB en fp32, considerablemente menor en bf16), aunque el dato exacto no se publica.
- GPU recomendadas: no disponibles. Dado el tamano del modelo base, es razonable esperar que funcione en GPUs consumer, pero la informacion proporcionada no especifica modelos concretos.
- Cabe en GPU consumer: muy probablemente si, por el tamano del modelo base (62M), aunque no se detalla que tarjetas concretas.
- Opciones de despliegue: el repositorio incluye el script `generate.py` del modelo base (checkout de `ThalisAI/solstice-62m-pixel-art`), el nodo LoRA de Pixel Art Nodes para ComfyUI y soporte de los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B.
- Latencia y throughput estimados: no disponibles. La unica referencia es que Regular con T5Gemma 2B es mas lento que Turbo 20-step con Prism 60M.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Rapunzel LoRA (ThalisAI) | Adaptador sobre base 62M | LoRA text-to-image | Sprites 32x32 | Apache 2.0 | Hugging Face |
| Solstice 62M pixel-art (modelo base) | 62M | Text-to-image | Pixel art en general | No disponible en la informacion | Hugging Face |
| Otros LoRA de personaje para modelos pixel art | No disponible | LoRA | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion consultada. Las alternativas mas cercanas serian otros LoRA de personaje sobre el mismo modelo base Solstice 62M, pero no se proporcionan datos de ninguno.

## Limitaciones y advertencias

- Riesgo de alucinacion visual: en prompts no activados (sin el nombre `Rapunzel`) el adaptador puede alterar detalles imprevistos; la model card cita como ejemplo que un caballero cambia su escudo por una espada levantada. Es necesario activar el personaje con su nombre al inicio del prompt.
- Sesgo de estilo: el modelo esta entrenado sobre sprites sinteticos de Krea 2 y un conjunto concreto de seis atuendos; otros estilos o ropas pueden no generalizar.
- Limitaciones de contexto y resolucion: el adaptador esta pensado para sprites de 32x32 y retratos; no se menciona soporte para resoluciones mayores ni para otras poses fuera de las descritas.
- Restricciones de licencia: licencia Apache 2.0 en el adaptador; sin embargo, debe verificarse la licencia del modelo base y del codificador de texto T5Gemma 2B, que la model card describe como una descarga restringida (gated).
- Dependencia del codificador de texto: el resultado cambia segun el codificador usado (Prism 60M, Prism 140M o T5Gemma 2B), lo que puede afectar a la reproducibilidad de las imagenes.
- Estado del modelo: publicado en diciembre de 2026 con cero descargas en el momento de la consulta; no hay evidencia de uso en produccion.
- Incompatibilidad potencial con otros LoRA: no se documenta el comportamiento al combinar este adaptador con otros LoRA sobre el mismo modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-rapunzel-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=rapunzel
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodo de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Prompts de ejemplo: `prompts.txt` en el repositorio del modelo
- Configuracion de entrenamiento: `train-config.json` en el repositorio del modelo
