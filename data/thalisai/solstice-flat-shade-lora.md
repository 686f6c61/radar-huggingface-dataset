# ThalisAI/solstice-flat-shade-lora

## Resumen

Solstice Flat Shade LoRA es un adaptador de bajo rango (LoRA) de tipo experimental desarrollado por ThalisAI (thalismind) para el modelo de generacion text-to-image Solstice 62M, especializado en pixel art. Su funcion es modificar el estilo de los sprites generados para sustituir los degradados y rampas de sombreado por rellenos planos de color, manteniendo los contornos oscuros y las marcas caracteristicas del sujeto. Se activa anteponiendo el disparador textual `flat colours` a cualquier caption.

El LoRA tiene rango 16 y 2,5 millones de parametros, y se distribuye en dos ficheros safetensors (fp32 y bf16). Se publica bajo licencia Apache 2.0 y esta pensado para integrarse en el flujo de generacion de Solstice 62M mediante `generate.py` o mediante el nodo LoRA de ComfyUI Pixel Art Nodes. Su relevancia radica en que ofrece un control de estilo determinista y barato en memoria (el pipeline completo cabe en 1,0 a 1,4 GB de VRAM con el encoder de texto alternativo Solstice Prism 60M) para un modelo pequeno de 62M de parametros.

La version publicada es d62-1211 (14 de diciembre de 2026) y solo es compatible con los pesos de la release d62-1211 del modelo base. La model card la califica explicitamente como experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Solstice 62M (text-to-image pixel art) |
| Parametros totales | 2,5 M (rango 16 sobre todas las capas lineales de atencion y MLP y capas de pixeles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32 y bf16 (dos ficheros safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`flat-shade.safetensors` en fp32 y `flat-shade.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre cada lineal de atencion y MLP del modelo base, ademas de las capas de pixeles del generador. El modelo base, Solstice 62M, es un modelo text-to-image de pixel art de 62 millones de parametros que funciona con un encoder de texto (por defecto uno con acceso restringido, o bien el alternativo Solstice Prism 60M). El LoRA no es independiente: requiere los pesos `d62-1211/teacher.safetensors` y el codigo `generate.py`/`model.py` del modelo base.

El entrenamiento se hizo con imagenes generadas por el propio modelo base (253 sujetos dibujados a partir de captions planos), a las que se aplico una edicion exacta de imagen: en cada sprite, toda area encerrada por pixeles de contorno oscuro tuvo sus colores agrupados por tono y cada grupo de tonos claros y oscuros se sustituyo por su tono medio. Se retuvieron 239 pares, de los cuales 24 se reservaron para validacion. La receta: AdamW con tasa 2e-4, batch 16, 3.000 pasos, mirroring activado, y la mitad de cada batch compuesta por el conjunto prior (sprites planos sin el disparador). La perdida de validacion bajo de 0,1046 (modelo base) a 0,0953 a los 1.500 pasos y a 0,0870 a los 3.000; se publico la salida de 3.000 pasos. La configuracion completa esta en `train-config.json`.

## Capacidades

- Aplicacion de estilo: transforma los sprites generados a rellenos planos (flatten de sombreado) manteniendo contornos oscuros y marcas.
- Control mediante el disparador textual `flat colours` antepuesto a cualquier caption; sin el disparador se conserva el sombreado original del modelo base.
- Gradacion del efecto via `--lora-strength` (1,0 es el estilo completo; por encima de 1,0 sobrepasa, por ejemplo a 1,25 los sujetos claros pierden color y se vuelven grises).
- Generacion text-to-image de pixel art de 32 px, heredada del modelo base.
- Integracion en ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No dispone de tool calling, capacidades de agente, vision, audio ni razonamiento multi-paso: es un adaptador de estilo de imagen, no un modelo de lenguaje.

## Casos de uso

- Generacion de sprites para videojuegos con paleta reducida: anteponer `flat colours` a captions de personajes u objetos produce sprites con un numero de colores por sprite reducido (mediana de 12 frente a 22 del modelo base en 16 captions y dos seeds), adecuado para assets de bajo coste cromatico.
- Creacion de iconos y miniaturas para interfaces retro: el efecto elimina brillos y rampas de sombreado conservando contornos, lo que resulta ideal para iconografia consistente a 32 px.
- Prototipado rapido de assets en pipelines de ComfyUI: el nodo LoRA permite activar y desactivar el estilo dentro de un grafo existente sin reentrenar el modelo base.
- Produccion de hojas de sprites con coherencia de estilo: al fijar el seed y la fuerza del LoRA se obtienen conjuntos homogeneos de sprites con el mismo tratamiento plano de color.
- Entorno de baja memoria (VRAM limitada): con el encoder Solstice Prism 60M el pipeline completo requiere 1,0 a 1,4 GB de GPU, por lo que puede ejecutarse en tarjetas de consumo modestas.
- Experimentacion e investigacion en edicion de estilo: el caso sirve como referencia para comparar metodos de estilo (trigger tokens, LoRA, edicion de imagen exacta) en modelos generativos pequenos.
- Generacion de variantes de un mismo sujeto con estilos contrastados: cargando o descargando el LoRA se compara el sprite con sombreado original (base) y con relleno plano, util para elegir variante en una hoja de diseño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos de la model card son la evolucion de la perdida de validacion (0,1046 en el modelo base; 0,0953 a 1.500 pasos; 0,0870 a 3.000) y la reduccion de colores por sprite (mediana de 22 en el base a 12 con fuerza 1,0 sobre 16 captions y dos seeds).

## Requisitos de hardware

- VRAM: 1,0 a 1,4 GB de memoria GPU para el pipeline completo usando el encoder alternativo `prism-60m` (Solstice Prism 60M). Con el encoder de texto por defecto (sujeto a acceso restringido) el requisito no se especifica en la informacion disponible.
- GPU recomendadas: no se indica una GPU concreta; por la huella de memoria, cabe en tarjetas de consumo de gama media-baja.
- Cabe en GPU de consumo: si, dado el rango de 1,0 a 1,4 GB con el encoder alternativo.
- Opciones de despliegue: `generate.py` del repositorio de Solstice 62M (inferencia directa) y ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Latencia y throughput: no disponibles.
- El adaptador pesa 2,5 M de parametros en 2,5 MB (fp32) o la mitad en bf16, por lo que la carga del LoRA es despreciable frente al modelo base.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Flat Shade LoRA (este) | LoRA sobre Solstice 62M | 2,5 M (rango 16) | No disponible | Apache 2.0 | Hugging Face |
| Solstice 62M (modelo base) | Text-to-image pixel art | 62 M | No disponible | No disponible | Hugging Face |
| Otros LoRA de Solstice 62M | LoRA sobre Solstice 62M | No disponible | No disponible | No disponible | Hugging Face (filtro `base_model:adapter:ThalisAI/solstice-62m-pixel-art`) |
| Solstice Prism 60M | Encoder de texto (T5-Gemma 2B) | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de terceros para comparar rendimiento cuantitativo con alternativas publicadas fuera del ecosistema Solstice.

## Limitaciones y advertencias

- Experimental: la propia model card la etiqueta como version experimental (d62-1211, 2026-12-14).
- Compatibilidad de pesos: el LoRA solo encaja con los pesos `d62-1211` del modelo base; no funciona con otras releases.
- Sobreimpulso del efecto: por encima de fuerza 1,0 degrada el resultado; a 1,25 los sujetos claros pierden color y salen grises.
- Cambia el dibujo, no solo el color: al mismo seed la pose del caballero o el giro de la silla varian respecto al modelo base, como ocurre con otros LoRA de estilo.
- Sujetos complejos se aplanan menos: las armaduras del caballero y la capa del arquero conservan varios tonos incluso a fuerza 1,0.
- Sin disparador se mantiene el sombreado, pero la imagen se desplaza en algunos prompts; para reproducir el sprite exacto del modelo base hay que descargar el LoRA.
- Sesgos conocidos: no se han documentado en la informacion disponible.
- Riesgo de alucinacion: no se documenta de forma especifica; es un modelo de generacion de imagen, con los riesgos propios de la generacion text-to-image sobre el modelo base.
- Idiomas: no disponibles; no consta el multilingue.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y el encoder de texto pueden tener condiciones propias (el encoder por defecto es de acceso restringido), que deben revisarse antes de produccion.
- Requiere los ficheros `generate.py`, `model.py`, `config.json`, `configs/` y `pytorch/d62-1211/teacher.safetensors` del repositorio del modelo base.

## Enlaces

- Repositorio del LoRA en Hugging Face: https://huggingface.co/ThalisAI/solstice-flat-shade-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Encoder de texto alternativo Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=flat-shade
- Embedding Atlas de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de ComfyUI Pixel Art: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Resto de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Configuracion de entrenamiento (`train-config.json`): en el repositorio del LoRA
