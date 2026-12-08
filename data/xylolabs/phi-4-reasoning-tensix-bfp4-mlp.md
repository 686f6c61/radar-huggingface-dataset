# Xylolabs/Phi-4-reasoning-Tensix-BFP4-MLP

## Resumen

Phi-4-reasoning-Tensix-BFP4-MLP es una cuantizacion del modelo microsoft/Phi-4-reasoning realizada por Xylolabs, orientada especificamente a la inferencia sobre aceleradores Tenstorrent Tensix (NPUs). Se trata de una variante de pesos empaquetados en formato block floating point (BFP4 y BFP8) que reduce el peso del repositorio hasta 11,034 GB empaquetados, frente a los aproximadamente 29,3 GB del checkpoint original en bf16. El modelo base es un transformer denso de 14.659.507.200 parametros (14,66 mil millones) especializado en razonamiento con modo de pensamiento explicito.

El problema que resuelve esta version es el despliegue eficiente del modelo base en hardware Tenstorrent, un ecosistema de NPUs alternativo a las GPU de NVIDIA. La cuantizacion aplica bfloat4_b a las capas MLP y bfloat8_b a la atencion, manteniendo el resto en bf16, con una divergencia media de KL de 0,015808 respecto al modelo BF16 sobre 14.528 posiciones de texto en ingles y coreano. Es relevante para equipos que evaluan alternativas de hardware para inferencia de modelos de razonamiento sin renunciar a la licencia MIT.

La ficha describe las caracteristicas del modelo base y las particularidades de esta cuantizacion. Conviene tener presente que los pesos estan pensados para el stack ttnn/tt-metal de Tenstorrent y que la model card no documenta el proceso de entrenamiento del modelo original ni publica resultados de benchmarks de tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Phi-4-reasoning); pesos cuantizados en block floating point para Tensix |
| Parametros totales | 14.659.507.200 (14,66 mil millones) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en MLP, BFP8 (bfloat8_b) en atencion, resto bf16 |
| Idiomas soportados | en (segun model card); el calculo de KL incluye texto coreano |
| Licencia | MIT |
| Formato de pesos | safetensors (empaquetado Tensix); requiere ttnn para despliegue en NPU |
| Tamano del repo | 29,3 GB; 11,034 GB empaquetados en bfp4/ |
| Modelo base | microsoft/Phi-4-reasoning |
| Libreria | transformers |
| Descargas | 154 |

## Arquitectura y entrenamiento

El modelo base microsoft/Phi-4-reasoning es un transformer denso de 14,66 mil millones de parametros con modo de razonamiento: genera un bloque de pensamiento antes de la respuesta final. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento del modelo original, el numero de tokens utilizados ni si hubo fases de RLHF o DPO; esa informacion corresponderia a la model card de Microsoft y no se incluye aqui.

La innovacion tecnica de esta version es el esquema de cuantizacion block floating point implementado en el repositorio tensix-bfp-gptq (v0.1.0). Las matrices MLP se almacenan en bfloat4_b y las de atencion en bfloat8_b, con el resto de tensores en bf16. El repositorio incluye utilidades pack_tensix.py y verify_grid.py para empaquetar las matrices y verificar el round-trip de valores en el dispositivo Tensix. La calidad de la cuantizacion se mide con divergencia KL media de 0,015808 frente a BF16 sobre 14.528 posiciones de WikiText-2 y Wikipedia en coreano.

## Capacidades

- Generacion de texto con modo de razonamiento: el modelo escribe un bloque de pensamiento (etiquetas think) antes de la respuesta, segun indica la model card.
- Razonamiento multi-paso derivado del modelo base Phi-4-reasoning.
- Generacion de codigo y matematicas: capacidades heredadas del modelo base, aunque no se documentan resultados especificos en esta ficha.
- Soporte de plantilla de chat mediante apply_chat_template del tokenizer.
- Capacidades multilingues limitadas: la model card declara solo ingles, aunque la evaluacion KL incluye coreano.
- Tool calling y function calling: no documentado en la informacion disponible.
- Vision y audio: no disponible; el pipeline es text-generation.

## Casos de uso

- Despliegue en NPUs Tenstorrent: el caso principal. Los pesos empaquetados en bfp4/ se cargan directamente en dispositivos Tensix mediante ttnn, lo que permite ejecutar un modelo de 14,66 mil millones de parametros en hardware alternativo a GPU con un peso empaquetado de 11,034 GB.
- Evaluacion de hardware para razonamiento: equipos que comparan el rendimiento de NPUs Tenstorrent frente a GPU pueden usar esta cuantizacion como referencia de calidad, dado el KL documentado de 0,015808 frente a BF16.
- Investigacion sobre cuantizacion block floating point: el repositorio incluye scripts de empaquetado y verificacion que permiten reproducir el esquema BFP4/BFP8 y medir su impacto en otras matrices.
- Prototipado de asistentes con razonamiento explicito: el modo de pensamiento permite inspeccionar la cadena de razonamiento antes de la respuesta, util en tareas de depuracion de prompts.
- Generacion de codigo en entornos con restricciones de memoria: la reduccion a 11,034 GB empaquetados facilita el despliegue en nodos con DRAM limitada en Tensix.
- Pipelines de inferencia con licencia permisiva: la licencia MIT del modelo base y de los pesos cuantizados permite integrar el modelo en productos comerciales sin restricciones de uso.

## Benchmarks y rendimiento

La model card solo publica la metrica de divergencia KL de la cuantizacion. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Valor |
|---|---|
| KL media a BF16 (BFP4) | 0,015808 |
| Posiciones evaluadas | 14.528 (WikiText-2 test y Wikipedia en coreano) |
| Tamano empaquetado | 11,034 GB |
| Tamano del repo | 29,3 GB |

## Requisitos de hardware

- VRAM/DRAM estimada: 11,034 GB para los pesos empaquetados en bfp4/; el checkpoint completo en bf16 ocupa aproximadamente 29,3 GB.
- Hardware objetivo: NPUs Tenstorrent Tensix mediante ttnn/tt-metal; no esta pensado para GPU convencionales en su formato empaquetado.
- GPU consumer: no disponible para el formato Tensix; la carga con transformers en bf16 requeriria del orden de 29 GB, fuera del alcance de la mayoria de GPU consumer.
- Opciones de despliegue: ttnn (Tenstorrent), transformers para carga en bf16, scripts pack_tensix.py y verify_grid.py del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Phi-4-reasoning-Tensix-BFP4-MLP (este) | 14,66 mil millones | no disponible | BFP4/BFP8 | MIT | Tenstorrent Tensix |
| microsoft/Phi-4-reasoning | 14,66 mil millones | no disponible | bf16 | MIT | GPU |
| Otras cuantizaciones del mismo base (GPTQ, AWQ) | 14,66 mil millones | no disponible | 4 bits / 8 bits | MIT | GPU |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia de 0,015808 de KL media respecto a BF16; puede degradar tareas sensibles a precision numerica.
- El modelo esta pensado para el stack ttnn de Tenstorrent; no es directamente utilizable en GPU sin reconvertir los pesos.
- La model card declara solo ingles como idioma soportado, pese a incluir coreano en la evaluacion KL.
- Riesgo de alucinacion inherente a los modelos de razonamiento; el modo de pensamiento no elimina errores factuales.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- La licencia MIT permite uso comercial, pero el codigo de las herramientas (pack_tensix.py, verify_grid.py) esta bajo Apache-2.0 y los cambios respecto al modelo base se listan en NOTICE.
- Los enlaces de la model card apuntan a un repositorio con nombre distinto (Phi-4-reasoning-Tenstorrent-Tensix) tras un renombrado en 2026-11-27; conviene verificar rutas antes de automatizar descargas.
- No hay resultados de benchmarks de tareas publicados para esta cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix/blob/main/LICENSE
