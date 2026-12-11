# Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4

## Resumen

Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4 es una cuantización del modelo microsoft/Phi-4-mini-reasoning realizada por Xylolabs para su ejecución sobre aceleradores Tensix de Tenstorrent. El modelo base es un transformer denso de 4.450.618.368 parámetros (aproximadamente 4,45 mil millones) orientado a razonamiento, publicado originalmente por Microsoft. Esta versión aplica block floating point de 4 bits (bfloat4_b) a las capas MLP y bfloat8_b a las capas de atención, manteniendo el resto de los pesos en bf16.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de un artefacto de despliegue: empaqueta los pesos en el formato nativo de tiles de Tensix para poder cargarlos directamente en NPUs de Tenstorrent mediante las librerías tt-metal y ttnn. El repositorio incluye dos carpetas, `bfp4/` (3,444 GB empaquetados) y `bfp4-packed/` (4,689 GB), con valores idénticos entre sí salvo el signo del cero.

El contexto de uso es, por tanto, la inferencia de un modelo de razonamiento de tamano medio en hardware de aceleración específico, no en GPUs convencionales. La licencia es MIT, heredada del modelo base, lo que facilita su uso comercial. El idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Phi-4-mini-reasoning) |
| Parametros totales | 4.450.618.368 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (MLP en bfloat4_b, atencion en bfloat8_b, resto bf16); carpeta empaquetada en tiles Tensix |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (indexados con model.safetensors.index.json), con scripts pack_tensix.py y verify_grid.py |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de aproximadamente 4,45 mil millones de parametros, disenado por Microsoft para tareas de razonamiento. La model card de esta version no detalla la composicion del dataset de entrenamiento ni el numero de tokens, y tampoco especifica si hubo RLHF o DPO; esos datos corresponden a la ficha del modelo original y no se reproducen aqui.

La innovacion tecnica de esta version es la cuantizacion en block floating point para Tensix. Las capas MLP se almacenan en bfloat4_b y las de atencion en bfloat8_b, mientras que el resto de pesos permanece en bf16. El autor reporta una divergencia media de KL frente a BF16 de 1,162884, calculada sobre 16.192 posiciones de texto en ingles y coreano (test de WikiText-2 y Wikipedia en coreano). La carpeta `bfp4-packed/` contiene los mismos valores almacenados como bytes de tile Tensix y requiere tensix-runner 1cd8d64 o posterior. Se incluyen scripts para empaquetar matrices (`pack_tensix.py`) y verificar la rejilla (`verify_grid.py`), ambos bajo Apache-2.0.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredados del modelo base Phi-4-mini-reasoning.
- Razonamiento matematico y resolucion de problemas, segun el proposito del modelo original.
- Generacion de codigo, como capacidad esperable de la familia Phi-4-mini.
- Ejecucion sobre NPUs Tensix de Tenstorrent mediante ttnn, tt-metal y tt-forge.
- Carga en transformers con `dtype="bfloat16"` y `device_map="auto"` para inferencia estandar.
- Soporte de plantilla de chat mediante `apply_chat_template` del tokenizador.
- Capacidades multilingues limitadas: el modelo declara solo ingles, aunque la evaluacion KL incluye texto coreano.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo thinking explicito.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar la carpeta `bfp4-packed/` en una NPU Tensix para servir inferencia de razonamiento sin GPU, usando tensix-runner y ttnn como capa de ejecucion.
- Evaluacion de cuantizacion BFP4: comparar la salida del modelo cuantizado contra BF16 usando la metrica KL reportada y los scripts de verificacion incluidos en el repositorio.
- Razonamiento asistido en entornos con restricciones de memoria: los 3,444 GB de la carpeta `bfp4/` permiten alojar el modelo en dispositivos con DRAM limitada frente a los aproximadamente 9 GB en bf16.
- Prototipado de pipelines de razonamiento: usar la API de transformers con la plantilla de chat para generar respuestas a preguntas de logica o matematicas en fase de desarrollo.
- Investigacion en formatos block floating point: el repositorio sirve como referencia reproducible para estudiar el impacto de bfloat4_b y bfloat8_b en la calidad de un modelo de 4,45 mil millones de parametros.
- Integracion en flujos tt-forge: incorporar los pesos empaquetados en grafos compilados para despliegues de inferencia de baja latencia en aceleradores Tenstorrent.
- Validacion de portabilidad: ejecutar el mismo modelo en transformers y en Tensix para detectar discrepancias numericas entre implementaciones.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia KL media frente a BF16 (bfp4/) | 1,162884 |
| Divergencia KL media frente a BF16 (bfp4-packed/) | 1,162884 |
| Posiciones evaluadas para KL | 16.192 (WikiText-2 test y Wikipedia en coreano) |
| Tamano empaquetado bfp4/ | 3,444 GB |
| Tamano empaquetado bfp4-packed/ | 4,689 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor remite a BENCHMARKS.md para la comparacion completa con rivales, pero su contenido no se incluye en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: no aplica directamente, ya que el destino principal son NPUs Tensix; para inferencia en GPU con la carpeta `bfp4/` en bf16 se requieren aproximadamente 9 GB de memoria.
- GPU recomendadas: no disponible en la informacion proporcionada; la carga en transformers con `device_map="auto"` permite GPUs con al menos 9-10 GB de memoria.
- Cabe en GPU de consumo: si, en modelos con 10 GB o mas de VRAM para la variante bf16; la variante cuantizada reduce el peso en disco a 3,444 GB.
- Opciones de despliegue: ttnn y tt-metal sobre hardware Tenstorrent, tensix-runner (version 1cd8d64 o posterior), tt-forge, y transformers para inferencia estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4 | 4,45 mil millones | no disponible | MIT | Hugging Face, cuantizado para Tensix |
| microsoft/Phi-4-mini-reasoning | 4,45 mil millones | no disponible | MIT | Hugging Face, pesos originales |
| Otras cuantizaciones del mismo modelo base | 4,45 mil millones | no disponible | MIT | no disponible en la informacion proporcionada |

La comparacion directa con alternativas de la misma categoria no esta documentada en la informacion disponible; el autor remite a BENCHMARKS.md, cuyo contenido no se incluye.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia media de KL de 1,162884 frente a BF16, lo que puede degradar la calidad en tareas sensibles a la precision numerica.
- El modelo declara soporte unicamente de ingles; el uso en castellano u otros idiomas no esta validado.
- No se documentan en la informacion disponible sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- El destino principal es hardware Tensix; la ejecucion en GPU es posible pero no es el escenario optimizado por el autor.
- La carpeta `bfp4-packed/` requiere una version concreta de tensix-runner (1cd8d64 o posterior); versiones anteriores pueden no cargar los pesos.
- La licencia MIT permite uso comercial, pero conviene revisar el archivo NOTICE para conocer los cambios respecto al modelo base.
- Los scripts `pack_tensix.py` y `verify_grid.py` estan bajo Apache-2.0, distinta de la licencia MIT de los pesos.
- No hay datos publicados de latencia, throughput ni rendimiento en tareas de razonamiento en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
