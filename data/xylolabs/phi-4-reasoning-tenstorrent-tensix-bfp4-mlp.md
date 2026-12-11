# Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Phi-4-reasoning-Tenstorrent-Tensix-BFP4-MLP es una cuantizacion del modelo microsoft/Phi-4-reasoning realizada por Xylolabs especificamente para las NPU Tensix de Tenstorrent. No se trata de un modelo nuevo, sino de una conversion de pesos que aplica block floating point (BFP) en formato bfloat4_b a las capas MLP y bfloat8_b a las capas de atencion, manteniendo el resto en bf16. El objetivo es hacer viable la inferencia de un modelo de razonamiento de 14.660 millones de parametros en hardware Tensix con un coste de memoria notablemente inferior al de los pesos en precision completa.

El modelo base, Phi-4-reasoning, es un transformer denso de Microsoft orientado a razonamiento multi-paso, con un bloque de pensamiento previo a la respuesta final. Esta version cuantizada conserva esa capacidad y la empaqueta en dos carpetas: `bfp4/` con los pesos en formato de rejilla y `bfp4-packed/` con los mismos valores almacenados como tiles Tensix. El tamano empaquetado es de aproximadamente 11 GB, frente a los 39,3 GB del repositorio completo, lo que reduce drasticamente los requisitos de memoria.

La relevancia actual radica en que permite desplegar un modelo de razonamiento de gama media en aceleradores Tenstorrent sin necesidad de GPUs de gran formato, con una degradacion de calidad medida y documentada (KL medio de 0,015808 frente a BF16 sobre 14.528 posiciones de texto en ingles y coreano). La licencia MIT del modelo base se mantiene, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Phi-4-reasoning) |
| Parametros totales | 14.659.507.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16); carpeta empaquetada en tiles Tensix |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (con metadatos `quant4.json` e indice de safetensors); variante empaquetada en tiles Tensix |

## Arquitectura y entrenamiento

El modelo base Phi-4-reasoning es un transformer denso de Microsoft entrenado para razonamiento. Esta ficha no dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo original, por lo que esos datos se consideran no disponibles en la informacion proporcionada. Lo que si se conoce es que el modelo genera un bloque de pensamiento (etiquetas think) antes de emitir la respuesta final, tal como indica la model card.

La innovacion tecnica de esta version reside en la cuantizacion BFP para Tensix: las matrices MLP se almacenan en bfloat4_b y las de atencion en bfloat8_b, mientras que el resto de tensores permanece en bf16. La carpeta `bfp4-packed/` contiene los mismos valores que `bfp4/` pero almacenados como bytes de tiles Tensix, y carga con tensix-runner 1cd8d64 o posterior. La model card indica que, al desempaquetar y comparar tensor a tensor con los ficheros publicados, los valores son identicos salvo por el signo del cero (-0.0 carga como +0.0), por lo que las metricas de precision de `bfp4/` aplican tambien a la version empaquetada.

## Capacidades

- Generacion de texto con razonamiento multi-paso: el modelo escribe un bloque de pensamiento antes de la respuesta final.
- Razonamiento y resolucion de problemas: el modelo base esta orientado a tareas de razonamiento, aunque no se detallan benchmarks concretos en la informacion disponible.
- Generacion de codigo y matematicas: capacidad esperable del modelo base, pero sin datos especificos en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modo de pensamiento previo a la respuesta es compatible con flujos de razonamiento encadenado, aunque no se documentan integraciones de agente.
- Capacidades multilingues: limitadas al ingles segun el campo `language` de la model card; no obstante, la evaluacion KL incluye texto coreano, lo que sugiere cierta competencia no declarada oficialmente.
- Capacidades especiales: decodificacion con temperatura, top_k y top_p configurables; el ejemplo de la model card usa `max_new_tokens=4096`, `temperature=0.8`, `top_k=50` y `top_p=0.95`.

## Casos de uso

- Razonamiento asistido en ingles: el modelo puede resolver problemas que requieren varios pasos gracias a su bloque de pensamiento previo, adecuado para tareas de analisis y sintesis donde la trazabilidad del razonamiento aporta valor.
- Despliegue en aceleradores Tenstorrent: la cuantizacion BFP4 permite ejecutar un modelo de 14.660 millones de parametros en NPU Tensix con unos 11 GB de pesos empaquetados, lo que encaja en entornos con hardware Tenstorrent y memoria limitada.
- Prototipado de pipelines de razonamiento: el modo de pensamiento y los parametros de muestreo documentados permiten integrar el modelo en flujos de generacion con control de temperatura y diversidad.
- Evaluacion de tecnicas de cuantizacion: la metrica KL frente a BF16 (0,015808 sobre 14.528 posiciones) sirve como referencia para comparar otras tecnicas de cuantizacion en el mismo hardware.
- Investigacion en eficiencia de inferencia: la separacion entre cuantizacion bfloat4_b para MLP y bfloat8_b para atencion ofrece un caso de estudio sobre el impacto diferencial de la precision por tipo de capa.
- Integracion en herramientas de verificacion Tensix: los scripts `pack_tensix.py` y `verify_grid.py` permiten empaquetar y verificar matrices en dispositivo, utiles en pipelines de validacion de pesos cuantizados.

## Benchmarks y rendimiento

La model card proporciona una metrica de fidelidad respecto a BF16, no benchmarks de tareas:

| Carpeta | Formatos | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|---|
| Xylolabs BFP4 `bfp4/` | MLP bfloat4_b; atencion bfloat8_b; resto bf16 | 11,034 | 0,015808 |
| Xylolabs BFP4, packed `bfp4-packed/` | Mismos valores que `bfp4/`, almacenados como tiles Tensix | 11,042 | 0,015808 |

La metrica KL cubre 14.528 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11 GB para los pesos empaquetados en BFP4; el repositorio completo ocupa 39,3 GB, pero la descarga selectiva de `bfp4/*` reduce el espacio necesario.
- GPU recomendadas: no se documentan GPU concretas; el modelo esta pensado para NPU Tensix de Tenstorrent.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada; la model card no confirma ejecucion en GPUs consumer.
- Opciones de despliegue: transformers con `device_map="auto"` y `dtype="bfloat16"` para la carpeta `bfp4/`; ttnn para cargar tensores en dispositivo Tensix; tensix-runner 1cd8d64 o posterior para la carpeta `bfp4-packed/`.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-reasoning-Tenstorrent-Tensix-BFP4-MLP (este) | 14.659.507.200 | no disponible | BFP4/BFP8/BF16 para Tensix | MIT | Hugging Face |
| microsoft/Phi-4-reasoning | no disponible en la informacion | no disponible | BF16 (original) | MIT | Hugging Face |
| Otras cuantizaciones de Phi-4-reasoning | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: la model card declara unicamente ingles; el uso en otros idiomas no esta garantizado, aunque la evaluacion KL incluya coreano.
- Perdida de precision: la cuantizacion BFP4 introduce una divergencia medible frente a BF16 (KL medio de 0,015808), que puede acumularse en generaciones largas o tareas sensibles a la precision numerica.
- Dependencia de hardware: el formato esta disenado para Tensix; la carpeta `bfp4-packed/` requiere tensix-runner 1cd8d64 o posterior y no es portable a otros aceleradores sin conversion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- Restricciones de licencia: MIT, igual que el modelo base; los scripts `pack_tensix.py` y `verify_grid.py` proceden de tensix-bfp-gptq v0.1.0 y estan bajo Apache-2.0, por lo que conviene revisar `CODE_LICENSE` si se redistribuyen.
- Caveat de produccion: el ejemplo de la model card usa `dtype="bfloat16"` con `device_map="auto"`, lo que implica que la carga en transformers no ejecuta directamente la cuantizacion BFP en GPU; para aprovechar el formato Tensix hay que usar ttnn o tensix-runner.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado y verificacion: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix/blob/main/LICENSE
