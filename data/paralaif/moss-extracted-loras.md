# paralaif/moss-extracted-loras

## Resumen

`paralaif/moss-extracted-loras` es una coleccion de seis adaptadores LoRA extraidos de distintos fine-tunes del modelo de imagen MOSS-Image, desarrollado por OpenMOSS-Team. El autor, paralaif, no entrena ningun modelo nuevo: aplica un metodo de extraccion de diferencias de pesos (weight diff) entre cada fine-tune y su modelo base para condensar el efecto del ajuste fino en un fichero LoRA de entre 466 MB y 1,08 GB. El repositorio incluye ademas el script `moss_extract_lora.py` que genera estos adaptadores.

El problema que resuelve es practico: los fine-tunes de MOSS-Image suelen distribuirse cuantizados (fp8, int8) y el modelo base tambien, de modo que cada matriz de pesos difiere del original por un ruido de redondeo de varios puntos porcentuales. El script simula ese ruido y conserva unicamente los valores singulares del cambio que sobresalen por encima de el, lo que determina el rango efectivo de cada capa. El resultado son LoRAs que reproducen entre el 9 % y el 100 % del efecto del fine-tune original, segun el caso.

Es relevante para quienes trabajan con ComfyUI y quieren aplicar estilos o ajustes de fine-tunes de MOSS-Image sin cargar checkpoints completos, aunque con la advertencia de que tres de los seis adaptadores son solo aproximaciones de fine-tunes completos. El repositorio tiene licencia Apache 2.0 y un tamano total de 3,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre MOSS-Image |
| Parametros totales | no disponible (depende del modelo base MOSS-Image) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los LoRA se extraen de fine-tunes en fp8/int8; el adaptador se guarda en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los adaptadores no se entrenan: se extraen mediante descomposicion en valores singulares de la diferencia de pesos entre un fine-tune y su modelo base. Para cada matriz, el script `moss_extract_lora.py` simula el ruido de cuantizacion (el base almacenado en el formato del fine-tune y el fine-tune almacenado en el formato del base) y conserva solo los valores singulares del cambio que superan ese umbral. El numero de valores conservados determina el rango de la capa, con un tope configurable mediante `--max-rank` (por defecto 128) y un minimo de `--min-rank` (4). Las capas sin direccion por encima del ruido se omiten. Las normas y sesgos modificados se guardan como `diff` / `diff_b`, y las proyecciones `q`, `k`, `v` separadas se fusionan en el formato `proj.qkv` de ComfyUI.

El script se ejecuta con el entorno Python de ComfyUI (variable `COMFYUI_DIR`, por defecto `~/AI/Comfy/ComfyUI`) y usa su funcion de desquantizacion. Parametros disponibles: `--base` (modelo del que se hizo el fine-tune), `--max-rank` (128), `--min-rank` (4), `--min-change` (0.003), `--keys` (filtro por regex) y `--report` (tabla por capa en JSON). La fidelidad de cada LoRA se midio sobre dos matrices de muestra, comparando el cambio reproducido frente al cambio total del fine-tune por encima del ruido de redondeo.

Los seis adaptadores y su fidelidad declarada son:

| Fichero | Fine-tune | Cargar sobre | Fidelidad | Tamano |
|---|---|---|---|---|
| `dirty_moss_v2_extracted.safetensors` | Dirty-MossV2 | SFT | ~100 % | 466 MB |
| `raehoshi_moss_v1.0_extracted.safetensors` | Raehoshi Moss Image v1.0 | Base | 93–97 % | 537 MB |
| `moss_yume_v01_extracted.safetensors` | MossYume v01 | SFT | 94–95 % (rango 256) | 1,08 GB |
| `moss_ad_extracted.safetensors` | MossAD | Base | 22–30 % | 543 MB |
| `moss_ooo_preview_0.1_extracted.safetensors` | MOSS OOO preview 0.1 | Base | 10–11 % | 505 MB |
| `kromoss_opd_priming_extracted.safetensors` | Kromoss OPD-priming | Base | 9–12 % | 543 MB |

## Capacidades

- Aplicacion de estilos y ajustes de fine-tunes de MOSS-Image sobre el modelo base correspondiente, sin cargar el checkpoint completo.
- Reproduccion casi exacta del efecto de tres fine-tunes concretos (Dirty-MossV2, Raehoshi Moss Image v1.0 y MossYume v01), con fidelidades del 93–100 %.
- Aproximacion parcial de tres fine-tunes completos (MossAD, MOSS OOO preview 0.1 y Kromoss OPD-priming), con fidelidades del 9–30 %.
- Integracion en flujos de ComfyUI mediante el nodo LoraLoaderModelOnly.
- Extraccion de nuevos LoRA a partir de otros fine-tunes de MOSS-Image mediante el script incluido.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un adaptador de pesos para generacion de imagen, no un modelo de lenguaje.

## Casos de uso

- Aplicacion de estilos artisticos en ComfyUI: cargar `raehoshi_moss_v1.0_extracted.safetensors` sobre MOSS-Image Base con LoraLoaderModelOnly para reproducir el estilo del fine-tune Raehoshi con un 93–97 % de fidelidad, sin necesidad de descargar el checkpoint completo.
- Prueba rapida de variantes estilisticas: cargar `dirty_moss_v2_extracted.safetensors` sobre MOSS-Image SFT para obtener practicamente el mismo resultado que el fine-tune Dirty-MossV2 (~100 % de fidelidad) con un fichero de solo 466 MB.
- Composicion de estilos: al ser adaptadores ligeros, permite encadenar varios LoRA en un mismo grafo de ComfyUI para combinar influencias, siempre que se carguen sobre el base correcto de cada uno.
- Reduccion de almacenamiento en produccion: sustituir checkpoints completos de fine-tunes por LoRAs de 466–1.080 MB reduce el espacio en disco y el tiempo de carga en pipelines de generacion por lotes.
- Extraccion de nuevos adaptadores: usar `moss_extract_lora.py` para convertir otros fine-tunes de MOSS-Image (propios o de terceros) en LoRAs, indicando el base correcto con `--base` y ajustando `--max-rank` y `--min-change` segun la fidelidad deseada.
- Investigacion sobre metodos de extraccion de LoRA: el script y sus parametros (`--min-change`, `--report`) sirven como referencia para estudiar como el ruido de cuantizacion afecta a la descomposicion de diferencias de pesos en modelos de imagen.
- Evaluacion comparativa de fine-tunes: cargar cada LoRA sobre su base permite comparar estilos de distintos autores con un coste de almacenamiento mucho menor que mantener todos los checkpoints completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la fidelidad de reconstruccion del cambio del fine-tune (columna "Keeps" de la tabla anterior), medida sobre dos matrices de muestra y no sobre renders. El autor indica explicitamente que los LoRAs aun no se han comparado con los fine-tunes originales en renders.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base MOSS-Image y de su cuantizacion, no del LoRA. Los adaptadores anaden entre 466 MB y 1,08 GB de pesos en memoria.
- GPU recomendadas: no disponible. El requisito vendra determinado por MOSS-Image Base o SFT.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base.
- Opciones de despliegue: ComfyUI con el nodo LoraLoaderModelOnly (unico metodo documentado). El script de extraccion requiere el entorno Python de ComfyUI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `paralaif/moss-extracted-loras` | LoRA sobre MOSS-Image | no disponible (466 MB–1,08 GB por adaptador) | no disponible | 9–100 % de fidelidad segun adaptador | Apache 2.0 | Hugging Face |
| Dirty-MossV2 (Sateluco) | Fine-tune completo de MOSS-Image | no disponible | no disponible | referencia original del LoRA al ~100 % | no disponible | Civitai |
| Raehoshi Moss Image v1.0 (Raelina) | Fine-tune completo de MOSS-Image | no disponible | no disponible | referencia original del LoRA al 93–97 % | Apache 2.0 | Civitai |
| MossYume v01 (SumomoLee) | Fine-tune completo de MOSS-Image (int8) | no disponible | no disponible | referencia original del LoRA al 94–95 % | Apache 2.0 | Hugging Face |

Los fine-tunes completos ofrecen el efecto integro, mientras que los LoRA extraidos reducen el tamano y permiten composicion, a costa de perder fidelidad en los casos de fine-tune completo (MossAD, OOO, Kromoss).

## Limitaciones y advertencias

- Los LoRA deben cargarse sobre el base indicado (MOSS-Image Base o SFT). Cargarlos sobre el otro base anade la diferencia entre ambos modelos y altera el resultado.
- MossAD, MOSS OOO preview 0.1 y Kromoss OPD-priming son fine-tunes completos: sus LoRA a rango 128 solo aproximan el efecto (9–30 % de fidelidad). Para el efecto completo hay que usar los checkpoints originales.
- La fidelidad se midio sobre dos matrices de muestra, no sobre renders; el autor no ha comparado aun los LoRA con los fine-tunes originales en imagenes generadas.
- El metodo depende de la simulacion del ruido de cuantizacion: si el fine-tune o el base usan formatos distintos a los asumidos, la extraccion puede degradarse.
- Riesgo de sesgos y alucinacion visual: no evaluado en la informacion disponible; hereda las caracteristicas del modelo base y del fine-tune de origen.
- Restricciones de licencia: el repositorio es Apache 2.0, pero los fine-tunes de origen tienen licencias propias (varias Apache 2.0, Dirty-MossV2 sin licencia indicada en la ficha). Verificar antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion por parte de la comunidad.
- No hay informacion sobre idiomas, contexto ni cuantizaciones soportadas por el modelo base en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/paralaif/moss-extracted-loras
- Modelo base MOSS-Image Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Modelo base MOSS-Image SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Dirty-MossV2 (Sateluco): https://civitai.com/models/3015644?modelVersionId=3473330
- Raehoshi Moss Image v1.0 (Raelina): https://civitai.com/models/3052988?modelVersionId=3472257
- MossYume v01 (SumomoLee): https://huggingface.co/SumomoLee/MossYume-int8
- MossAD (RicemanT): https://huggingface.co/RicemanT/MossAD-Demo
- MOSS OOO preview 0.1 (oron1208): https://huggingface.co/oron1208/MOSS_OOO_preview_0.1
- Kromoss OPD-priming (lodestones): https://huggingface.co/lodestones/Kromoss
