# netprojects/Hy-MT3-7B-MLX-4bit

## Resumen

Hy-MT3-7B-MLX-4bit es una conversion cuantizada a 4 bits del modelo de traduccion multilingue tencent/Hy-MT3-7B, realizada con mlx-lm por NetProjects (Internet Projects Ltd) para ejecutarse en Apple Silicon. El modelo base pertenece a la familia Hy-MT3 de Tencent, publicada el 24 de noviembre de 2026 en tamanos 1.8B, 7B y 30B-A3B, y cubre la traduccion entre aproximadamente 100 idiomas y dialectos, incluidos los 33 idiomas de Hy-MT2, cinco idiomas minoritarios chinos y 64 idiomas anadidos como griego, rumano, hungaro y las lenguas nordicas y balticas.

Hy-MT3-7B es el modelo intermedio de la familia: denso, de 32 capas, situado entre el modelo on-device de 1.8B y el buque insignia 30B-A3B. Segun Tencent, frente a Hy-MT2 reduce un 43% las mistraducciones, un 74% las omisiones o adiciones y un 40% los errores de seguimiento de instrucciones sobre datos reales.

La relevancia de esta build concreta es que permite ejecutar un modelo de traduccion de 7B en Macs de 8 GB de memoria unificada: el repositorio ocupa 4,2 GB y el autor lo recomienda como la opcion de mayor tamano de modelo para equipos de 8 GB, con un 97,7% de coincidencia en el siguiente token frente al original en bf16 y 10/10 en su prueba de humo de traduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 32 capas (hunyuan_v1_dense), modelo base tencent/Hy-MT3-7B |
| Parametros totales | 7B (segun la nomenclatura del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada; la receta de Tencent sugiere entradas de hasta unos 8K tokens |
| Tipos de cuantizacion | 4-bit afina, grupo de tamano 64 (MLX); existen builds de 6 y 8 bits del mismo autor |
| Idiomas soportados | Aproximadamente 100 idiomas y dialectos segun la familia Hy-MT3; el campo de idiomas del repositorio no esta disponible |
| Licencia | Apache-2.0 (archivo LICENSE.txt de Tencent sin modificar) |
| Formato de pesos | MLX safetensors (repositorio de 4,2 GB) |

## Arquitectura y entrenamiento

El modelo base Hy-MT3-7B es un transformer denso de 32 capas de la familia hunyuan_v1_dense. Se trata de un modelo especializado en traduccion, no de un modelo generativo generalista, aunque se maneja mediante instrucciones en lenguaje natural con plantillas de chat. Tencent no detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO; la model card original y el informe tecnico (arXiv 2611.27673) recogen esos datos.

El proceso de esta build es una conversion mecanica: los pesos de la revision `f83bea8` de tencent/Hy-MT3-7B se convirtieron con mlx-lm y se cuantizaron a 4 bits con cuantizacion afina y grupo de 64. El autor verifico en un MacBook Pro M5 Max (128 GB) con mlx-lm 0.32.2 que todos los archivos de origen coinciden con los hashes SHA-256 del Hub, que el 97,7% de los proximos tokens mas probables coinciden con bf16 sobre 217 posiciones generadas y que la prueba de humo de traduccion pasa 10/10. Tencent recomienda temperatura 0.7, top_p 0.6, top_k 20, penalizacion de repeticion 1.05, hasta 4.096 tokens nuevos y sin prompt de sistema por defecto.

## Capacidades

- Traduccion entre aproximadamente 100 idiomas y dialectos, incluidos los 64 idiomas anadidos en la generacion Hy-MT3 (griego, rumano, hungaro, nordicos y balticos).
- Traduccion bidireccional: el autor verifica tanto traduccion a griego, chino, japones, aleman, frances, espanol, arabe y ruso como hacia el ingles desde griego y chino.
- Soporte de listas de terminologia mediante plantillas de prompt con formato "`term` translates to `translation`".
- Control de estilo y preferencias personales via instrucciones en el prompt.
- Traduccion que preserva delimitadores.
- Traduccion de datos estructurados (JSON, XML).
- Instrucciones en lenguaje natural con plantilla de chat (rol de usuario), sin prompt de sistema por defecto.
- Ejecucion local en Apple Silicon mediante MLX, con servidor compatible con OpenAI.
- No disponible: tool calling, modo thinking, vision, audio ni razonamiento general; el pipeline declarado es exclusivamente `translation`.

## Casos de uso

- Traduccion de documentos largos en local: el modelo acepta entradas de hasta unos 8K tokens y genera hasta 4.096 tokens nuevos, por lo que se puede emplear para traducir articulos, informes o contratos por bloques en un Mac sin enviar datos a la nube.
- Localizacion de aplicaciones y contenido web: con las plantillas para preservar delimitadores y traducir JSON o XML, se pueden localizar ficheros de recursos, cadenas de interfaz y datasets estructurados manteniendo la sintaxis intacta.
- Traduccion con glosario corporativo: la plantilla de listas de terminologia ("`term` translates to `translation`") permite fijar terminologia de producto o legal y un estilo determinista, util en entornos con vocabulario controlado.
- Atencion al cliente multilingue en servidor local: mediante `mlx_lm.server` con API compatible con OpenAI se puede desplegar un endpoint de traduccion en un equipo Apple para traducir conversaciones entrantes en tiempo real sin depender de servicios externos.
- Traduccion de audio o subtitulos en un flujo de trabajo de edicion: el modelo traduce cada segmento de subtitulo a los idiomas objetivo dentro de un pipeline que separa transcripcion y renderizado, con la ventaja de que el texto no sale del equipo.
- Investigacion y evaluacion de traduccion: al correr con 4,2 GB en una GPU de Apple, sirve para generar traducciones de referencia rapidas en estudios comparativos o para construir datasets paralelos sin coste de API.
- Uso embebido en MacBooks de 8 GB: es la build de 7B mas ligera de la familia y permite traduccion on-device en portatiles modestos, aunque el autor la considera por debajo de las builds de 6 y 8 bits en fidelidad.

## Benchmarks y rendimiento

El autor proporciona una prueba de fidelidad frente a bf16 (coincidencia del siguiente token mas probable) y una prueba de humo de traduccion, no benchmarks academicos estandar.

| Metrica | 6-bit | 8-bit | 4-bit (esta build) | bf16 (referencia) |
|---|---|---|---|---|
| Tamano | 6,1 GB | 8,0 GB | 4,2 GB | No disponible |
| Coincidencia de siguiente token con bf16 | 100,0% | 99,5% | 97,7% (217 posiciones) | — |
| Prueba de humo de traduccion | 10/10 | 10/10 | 10/10 | 10/10 |
| Memoria Mac sugerida | 16 GB+ | 16 GB+ | 16 GB+ (segun tabla del autor); el selector indica que cabe en 8 GB | — |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, BLEU o COMET) en la informacion disponible para esta build.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon exclusivamente (libreria MLX); no es ejecutable en GPUs NVIDIA ni CPU x86 con los formatos incluidos.
- Tamano en disco y memoria de los pesos: 4,2 GB.
- Memoria unificada: el autor indica 16 GB+ como sugerencia en la tabla de builds, pero el selector de su model card coloca esta build de 4-bit como la opcion de modelo mayor para Macs de 8 GB. La memoria sugerida se calcula como el menor tamano cuyo limite por defecto de memoria de GPU contiene el pico observado mas 2 GB; documentos largos necesitan mas.
- Pruebas realizadas en: MacBook Pro M5 Max de 128 GB con mlx-lm 0.32.2.
- Despliegue: `mlx_lm.generate` desde linea de comandos, `mlx_lm` en Python y `mlx_lm.server` con API compatible con OpenAI en el puerto indicado.
- Alternativas en la misma familia segun memoria disponible: 7B 6-bit (6,1 GB) y 8-bit (8,0 GB) para 16 GB; 30B-A3B en 4-bit (16,9 GB) para 32 GB, 6-bit (24,4 GB) para 48 GB y 8-bit (32,0 GB) para 64 GB o mas.
- Latencia y throughput: no disponibles. El autor solo reporta la coincidencia de tokens y la prueba de humo, sin mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Hy-MT3-7B-MLX-4bit (esta build) | 7B denso | No disponible (entradas de ~8K en la receta de Tencent) | MLX 4-bit, Apple Silicon, 4,2 GB | Apache-2.0 | 97,7% de coincidencia con bf16, 10/10 en prueba de humo |
| tencent/Hy-MT3-7B (bf16) | 7B denso | No disponible | Safetensors bf16 | Apache-2.0 | Referencia de calidad; requiere mas memoria |
| netprojects/Hy-MT3-7B-MLX-6bit | 7B denso | No disponible | MLX 6-bit, 6,1 GB | Apache-2.0 | 100,0% de coincidencia con bf16; recomendada por el autor |
| netprojects/Hy-MT3-7B-MLX-8bit | 7B denso | No disponible | MLX 8-bit, 8,0 GB | Apache-2.0 | 99,5% de coincidencia con bf16 |
| netprojects/Hy-MT3-1.8B-MLX-4bit | 1.8B | No disponible | MLX 4-bit, 1,0 GB | Apache-2.0 (heredada del modelo base) | Opcion para Macs de 8 GB cuando prima el tamano |
| netprojects/Hy-MT3-30B-A3B-MLX-6bit | 30B-A3B (MoE) | No disponible | MLX 6-bit, 24,4 GB | Apache-2.0 (heredada del modelo base) | Buque insignia de la familia; requiere 48 GB |

Comparativa con modelos de traduccion de otros fabricantes: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es una build no oficial: NetProjects declara no estar afiliada a Tencent. La licencia Apache-2.0 se hereda del modelo base y el archivo LICENSE.txt es el de Tencent sin cambios.
- Solo funciona con MLX sobre Apple Silicon; no es utilizable en GPUs NVIDIA, TPUs o CPU x86 sin reconversion.
- La cuantizacion a 4 bits introduce deriva respecto a bf16: un 2,3% de posiciones generan un siguiente token distinto al original en las pruebas del autor, lo que en traduccion puede manifestarse como cambios lexicos o de matiz.
- La prueba de humo del autor es muy limitada (10 prompts, salida no vacia y en el alfabeto o idioma objetivo); no mide BLEU, COMET ni calidad frente a errores semanticos.
- Riesgo de alucinacion y omisiones en textos largos: no se han publicado evaluaciones de fidelidad en documentos extensos para esta build, y el propio autor advierte que los documentos largos necesitan mas memoria.
- La ventana de contexto real del modelo no esta documentada en el repositorio; la receta de Tencent sugiere entradas de hasta unos 8K tokens, lo que limita documentos de gran extension sin troceado.
- No dispone de prompt de sistema por defecto; hay que construir el prompt con la plantilla de chat y las instrucciones de traduccion explicitas.
- Sin soporte de tool calling, agentes, vision ni razonamiento general: es un modelo de traduccion, no un asistente generalista.
- Los sesgos linguisticos y culturales del modelo base no estan medidos en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Build de 6 bits: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-8bit
- Build 1.8B 8-bit: https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-8bit
- Build 1.8B 4-bit: https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-4bit
- Build 30B-A3B LayerFit 4-bit: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-LayerFit-MLX-4bit
- Build 30B-A3B 6-bit: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-6bit
- Build 30B-A3B 8-bit: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-8bit
- Catalogo de builds del autor: https://huggingface.co/netprojects
- Web del autor: https://netprojects.com
- Informe tecnico citado: arXiv 2611.27673
