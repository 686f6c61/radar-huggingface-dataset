# WijewardhanaNT/bx_stage1_xh_10000_BLOOMZ-3B-instruct

## Resumen

`WijewardhanaNT/bx_stage1_xh_10000_BLOOMZ-3B-instruct` es un adaptador LoRA publicado en Hugging Face por el usuario WijewardhanaNT sobre el modelo base `bigscience/bloomz-3b`. Se trata de un repositorio experimental de ajuste fino (fine-tuning) con PEFT, orientado a generacion de texto, cuyo nombre sugiere un entrenamiento de etapa 1 sobre datos etiquetados con el codigo `xh` (posiblemente xhosa) y 10.000 ejemplos, aunque la model card no confirma ninguno de estos extremos.

El interes practico es limitado pero documental: el adaptador no supera las 0 descargas ni los 0 "likes" en el momento de la consulta, la model card conserva las plantillas sin rellenar de Hugging Face ("More Information Needed" en todas las secciones) y no se declara licencia ni idiomas. Aun asi, es un ejemplo representativo de como se publican adaptadores PEFT sobre modelos multilingues de 3.000 millones de parametros y de los riesgos de trazabilidad cuando no se documenta el procedimiento de entrenamiento.

El repositorio ocupa 12,3 GB, un tamano desproporcionado para un adaptador LoRA tipico, lo que sugiere que incluye pesos adicionales (posiblemente el modelo base fusionado o checkpoints intermedios). Cualquier evaluacion en produccion deberia tratarlo como material no verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (BLOOM) con adaptador LoRA via PEFT sobre `bigscience/bloomz-3b` |
| Parametros totales | 3.000 millones en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base BLOOMZ-3B usa 2048 tokens) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (el nombre del repo sugiere `xh`, sin confirmar) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); el repo pesa 12,3 GB |
| Libreria | peft 0.21.0, transformers |
| Pipeline | text-generation |
| Modelo base | bigscience/bloomz-3b |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) aplicado sobre `bigscience/bloomz-3b`, un transformer decoder-only de 3.000 millones de parametros desarrollado por BigScience como version instruida de BLOOMZ. La libreria declarada es `peft`, con la etiqueta `base_model:adapter:bigscience/bloomz-3b`, lo que indica que para usarlo hay que cargar primero el modelo base y despues superponer el adaptador.

No hay informacion publicada sobre la composicion del dataset de entrenamiento, el numero de tokens, la tasa de aprendizaje, el rango LoRA, el regimen de precision (fp16/bf16) ni si hubo RLHF o DPO. El identificador `bx_stage1_xh_10000` sugiere un entrenamiento en dos etapas con 10.000 muestras y un codigo de idioma `xh`, pero es una inferencia a partir del nombre y no un dato documentado. Tampoco se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto autoregresiva en el modelo base BLOOMZ-3B, heredada del checkpoint original (capacidad del adaptador no verificada).
- Ajuste fino instruccional sobre un subconjunto de datos no especificado; se desconoce el dominio y el idioma objetivo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue especifica mas alla del modelo base, que cubre 46 lenguajes naturales y 13 lenguajes de programacion segun la documentacion de BLOOM.
- No se documenta modo de razonamiento (thinking), vision ni audio.
- Uso previsto segun pipeline: generacion de texto.

## Casos de uso

- Experimentacion academica con adaptadores LoRA: el repositorio sirve como ejemplo reproducible de como se estructura un adaptador PEFT sobre un modelo de 3B, aunque la falta de hiperparametros limita la reproducibilidad.
- Pruebas de ajuste fino en lenguas de bajos recursos: si el codigo `xh` corresponde a xhosa, el adaptador podria emplearse en experimentos de traduccion o generacion en esa lengua, siempre que se valide frente al modelo base y se disponga de una licencia clara que hoy no consta.
- Investigacion sobre trazabilidad de modelos: util como caso de estudio sobre model cards incompletas y sobre repositorios con tamanos anom alos (12,3 GB para un adaptador).
- Comparacion de adaptadores sobre BLOOMZ-3B: puede usarse como referencia negativa o linea base en estudios que evaluen la calidad de adaptadores publicados sin documentacion.
- Generacion de texto en prototipos internos: solo con caracter exploratorio y tras evaluar manualmente las salidas, dado que no hay benchmarks ni licencia declarada.
- Fine-tuning encadenado: el adaptador puede cargarse con `PeftModel` sobre `bigscience/bloomz-3b` para continuar el entrenamiento en una segunda etapa, si el investigador dispone del dataset original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base BLOOMZ-3B: aproximadamente 6-7 GB en fp16 en GPU, 12 GB o mas si se ejecuta en fp32, y 2-4 GB con cuantizacion de 4 bits (los pesos cuantizados del adaptador no estan publicados y habria que aplicarlos manualmente).
- GPU recomendadas: A100 40 GB o H100 para entrenamiento o inferencia de mayor throughput; RTX 3090/4090 (24 GB) para inferencia en fp16 con comodidad; unidades con 8-12 GB si se cuantiza el modelo base.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070 en fp16 con margen ajustado; en tarjetas de 8 GB solo con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: `transformers` + `peft` (ruta natural, cargando el adaptador con `PeftModel.from_pretrained`), vLLM (compatible con BLOOM si se fusiona el adaptador), TGI, y conversiones a GGUF para llama.cpp u Ollama si se fusionan los pesos y se cuantiza el modelo resultante.
- Latencia y throughput estimados: no disponibles (no hay mediciones publicadas). Como referencia cualitativa, un modelo de 3B en RTX 4090 en fp16 suele generar decenas de tokens por segundo, pero este dato no procede de la informacion del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `WijewardhanaNT/bx_stage1_xh_10000_BLOOMZ-3B-instruct` | 3B (base) + adaptador | no disponible | no disponible | Hugging Face, 0 descargas | Model card sin documentar |
| `bigscience/bloomz-3b` (modelo base) | 3B | 2048 | BigScience RAIL | Hugging Face, ampliamente descargado | Referencia obligada para evaluar el adaptador |
| `bigscience/bloom-3b` | 3B | 2048 | BigScience RAIL | Hugging Face | Version no instruida de BLOOM |
| Otros adaptadores PEFT sobre bloomz-3b | 3B + LoRA | 2048 | variable | Hugging Face | No disponible comparacion cuantitativa |

La licencia del modelo base (BigScience RAIL) impone restricciones de uso comercial que no se reflejan en este repositorio al no declararse licencia propia.

## Limitaciones y advertencias

- La model card esta sin rellenar: no hay informacion sobre datos, hiperparametros, autor, financiacion ni uso previsto.
- No se declara licencia, lo que bloquea legalmente cualquier uso comercial sin aclaracion previa del autor y sin analizar las condiciones del modelo base (BigScience RAIL).
- No se confirman los idiomas soportados; el codigo `xh` del nombre es una inferencia no verificada.
- Riesgo alto de alucinacion y de comportamientos no deseados por la ausencia de evaluacion publicada.
- El tamano del repositorio (12,3 GB) es inconsistente con un adaptador LoRA de rangos habituales y puede indicar pesos extra o errores de subida; conviene inspeccionar los ficheros antes de descargarlo.
- Cero descargas y cero "likes": no existe comunidad que haya validado su funcionamiento.
- Reproducir el modelo requiere cargar `bigscience/bloomz-3b` y el adaptador con `peft` 0.21.0 o compatible; las versiones antiguas de PEFT pueden fallar.
- No apto para produccion sin una evaluacion completa y sin obtener aclaraciones del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WijewardhanaNT/bx_stage1_xh_10000_BLOOMZ-3B-instruct
- Modelo base: https://huggingface.co/bigscience/bloomz-3b
- Modelo base alternativo: https://huggingface.co/bigscience/bloom-3b
- Paper de BLOOM: https://arxiv.org/abs/2211.05100
- Paper de BLOOMZ / mT0: https://arxiv.org/abs/2211.01786
- Paper de PEFT (referenciado en etiquetas): https://arxiv.org/abs/1910.09700
- Paper de LoRA: https://arxiv.org/abs/2106.09685
- Libreria PEFT: https://github.com/huggingface/peft
