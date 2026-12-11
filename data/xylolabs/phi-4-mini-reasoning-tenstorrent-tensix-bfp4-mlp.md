# Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP es una cuantizacion del modelo microsoft/Phi-4-mini-reasoning, publicada por Xylolabs, orientada especificamente a la inferencia sobre aceleradores NPU de Tenstorrent (arquitectura Tensix). No se trata de un modelo nuevo entrenado desde cero, sino de una conversion de pesos que aplica cuantizacion en bloque de coma flotante (block floating point, BFP) a las capas MLP en formato bfloat4_b y a las capas de atencion en bfloat8_b, manteniendo el resto en bf16.

El modelo base, Phi-4-mini-reasoning, es un transformer denso de aproximadamente 3.800 millones de parametros (4.450.618.368 parametros totales segun los pesos safetensors de este repositorio) especializado en razonamiento paso a paso con etiquetas think. Esta version cuantizada reduce el peso empaquetado a 3,444 GB en formato BFP4 y 4,689 GB en la variante empaquetada como tiles de Tensix, lo que facilita su despliegue en hardware de Tenstorrent con memoria limitada.

Su relevancia actual radica en que democratiza el despliegue de un modelo de razonamiento compacto sobre hardware alternativo a las GPU de NVIDIA, con una licencia MIT permisiva y herramientas publicas (tensix-bfp-gptq y tensix-runner) para reproducir el proceso y verificar la fidelidad numerica frente a la version BF16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Phi-4-mini-reasoning), cuantizado en bloque BFP para Tensix |
| Parametros totales | 4.450.618.368 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLP en bfloat4_b, atencion en bfloat8_b, resto en bf16; variantes BFP4 y BFP4-packed |
| Idiomas soportados | en (segun la model card); los datos de calibracion KL incluyen texto en ingles y coreano |
| Licencia | MIT |
| Formato de pesos | safetensors (carpetas bfp4/ y bfp4-packed/), con metadatos quant4.json e index de safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Phi-4-mini, disenado por Microsoft para tareas de razonamiento con cadenas de pensamiento explicitas. Esta publicacion no incluye informacion sobre el entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF o DPO); la model card solo describe el proceso de cuantizacion posterior. La innovacion tecnica principal es la aplicacion de block floating point (BFP) con formatos bfloat4_b y bfloat8_b sobre los pesos, empaquetados como tiles nativos de Tensix para su carga directa mediante ttnn.

La calibracion se evalua con divergencia KL sobre 16.192 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), obteniendo un KL medio de 1,162884 respecto a BF16. La carpeta bfp4-packed contiene los mismos valores que bfp4 pero almacenados como bytes de tile Tensix, y se verifica tensor a tensor que son identicos salvo el signo del cero (-0,0 se carga como +0,0). El repositorio incluye scripts pack_tensix.py y verify_grid.py (Apache-2.0) para empaquetar y verificar la fidelidad numerica en dispositivo.

## Capacidades

- Generacion de texto y razonamiento paso a paso con etiquetas think, heredadas del modelo base Phi-4-mini-reasoning.
- Razonamiento matematico y resolucion de problemas de varios pasos.
- Generacion de codigo y explicaciones tecnicas.
- Conversacion multi-turno mediante plantilla de chat (apply_chat_template).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta version cuantizada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente en la model card.
- Capacidades multilingues: la model card declara solo ingles; la calibracion incluye coreano, pero no se garantiza calidad en ese idioma.
- Capacidades de vision o audio: no disponibles.
- Ejecucion sobre NPU Tenstorrent Tensix mediante ttnn y tt-metal, ademas de inferencia estandar con transformers.

## Casos de uso

- Razonamiento asistido en entornos con NPU Tenstorrent: el modelo puede desplegarse en aceleradores Tensix con 3,444 GB de pesos BFP4, lo que permite ejecutar un modelo de razonamiento alli donde no hay GPU NVIDIA disponible.
- Prototipado de agentes de razonamiento en local: al ser un modelo compacto de 4.450 millones de parametros, cabe en memoria de dispositivo y permite iterar sobre prompts con etiquetas think sin costes de API.
- Generacion de codigo en pipelines de desarrollo: puede integrarse en herramientas de autocompletado o revision de codigo, con la ventaja de una licencia MIT que permite uso comercial sin restricciones.
- Educacion y tutoria automatica: su capacidad de razonamiento paso a paso lo hace adecuado para explicar problemas matematicos o logicos desglosando el proceso.
- Evaluacion de cuantizacion y hardware alternativo: sirve como banco de pruebas para medir la degradacion KL de BFP4 frente a BF16 en cargas reales de razonamiento.
- Investigacion en eficiencia energetica: al ejecutarse sobre Tensix, permite comparar consumo y latencia frente a GPU en tareas de generacion de texto con cadenas de pensamiento.
- Despliegue en entornos con requisitos de empaquetado estricto: la variante bfp4-packed carga directamente tiles de Tensix, simplificando la integracion en runtimes de produccion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL medio frente a BF16 (BFP4) | 1,162884 |
| Posiciones evaluadas | 16.192 (WikiText-2 test y Wikipedia en coreano) |
| Tamano empaquetado BFP4 | 3,444 GB |
| Tamano empaquetado BFP4-packed | 4,689 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible para esta version cuantizada. La model card remite a BENCHMARKS.md para la comparacion completa con rivales, pero ese contenido no se ha proporcionado.

## Requisitos de hardware

- VRAM estimada: no aplica directamente, ya que el objetivo es NPU Tensix; para inferencia en GPU con la variante bfp4 se requiere al menos el tamano de los pesos (3,444 GB) mas overhead de activaciones y contexto.
- GPU recomendadas: no especificadas en la informacion disponible; el modelo esta pensado para Tenstorrent Tensix.
- Compatibilidad con GPU de consumo: por tamano (4.450 millones de parametros) cabria en GPUs con 8-12 GB de VRAM en bf16, pero no se documenta soporte oficial.
- Opciones de despliegue: transformers (dtype bfloat16, device_map auto), ttnn/tt-metal sobre Tensix, tensix-runner (commit 1cd8d64 o posterior) para la variante packed.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP | 4.450 millones | no disponible | MIT | Cuantizado BFP4 para Tensix |
| microsoft/Phi-4-mini-reasoning (base) | ~3.800 millones | no disponible | MIT | Razonamiento en bf16 |
| Otras cuantizaciones GGUF/AWQ de Phi-4-mini | no disponible | no disponible | MIT | Cuantizacion para GPU/CPU |

No se dispone de datos de rendimiento comparativo con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 1,162884 frente a BF16, lo que puede degradar la calidad en tareas de razonamiento largo.
- La model card declara solo soporte de ingles; el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- La variante bfp4-packed requiere tensix-runner 1cd8d64 o posterior; versiones anteriores pueden no cargar los tiles correctamente.
- El proceso de cuantizacion se ha validado con un conjunto limitado de texto (16.192 posiciones); el comportamiento en dominios especializados no esta evaluado.
- Aunque la licencia es MIT, conviene revisar el archivo NOTICE para conocer los cambios respecto al modelo base.
- No se documentan sesgos especificos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tensix runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
