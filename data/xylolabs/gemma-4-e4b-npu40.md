# Xylolabs/gemma-4-E4B-NPU40

## Resumen
Xylolabs/gemma-4-E4B-NPU40 es un paquete compilado y cuantizado del decodificador de texto de google/gemma-4-E4B, empaquetado por Xylolabs Inc. en formato n40pack para tarjetas NPU PCIe, mediante el compilador xylo-npu-compiler. El repositorio contiene un unico artefacto de pesos en precision W8A16 (variante Global8) que ocupa 8.28 GB y se corresponde con la revision 11b8250ef59eb3ebc5dae7b21144d7b84f2c06dd del modelo base.

El interes de este paquete no esta en el modelo subyacente (ya disponible en Hugging Face bajo licencia Apache 2.0), sino en su ejecucion offline sobre aceleradores NPU con el runtime npu40-rt, lo que permite desplegar inferencia de texto fuera de GPUs convencionales. El repo fue creado el 20 de diciembre de 2026 y actualizado el 31 de diciembre de 2026, con 0 descargas y 0 likes en el momento de redactar esta ficha.

El paquete se publica bajo la licencia propietaria xylolabs-proprietary-1.0, que cubre los archivos compilados y los textos, mientras que el modelo original mantiene su licencia Apache 2.0. Un aviso importante de la model card: los archivos usan el layout de contenedor anterior, por lo que npu40-rt solo podra cargarlos cuando copias convertidas sustituyan las actuales en este repositorio.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (decodificador de texto de google/gemma-4-E4B, compilado para NPU PCIe) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16 con estrategia Global8 (esquema de xylo-npu-compiler) |
| Idiomas soportados | ingles, coreano y multilingue (segun etiquetas de la model card) |
| Licencia | xylolabs-proprietary-1.0 para los archivos compilados; Apache 2.0 para el modelo base google/gemma-4-E4B |
| Formato de pesos | n40pack (unico archivo: gemma4_e4b_w8a16o16_global8.n40pack, 8.28 GB) |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna del decodificador de texto de gemma-4-E4B: la model card solo indica que el paquete reproduce el decodificador de texto de esa revision y lo compila para una tarjeta NPU PCIe mediante xylo-npu-compiler. El modelo base pertenece a la familia Gemma 4 de Google, pero esta ficha no dispone de datos sobre numero de capas, dimensiones de atencion, mecanismos alternativos de atencion ni tipo de normalizacion.

En cuanto al proceso de cuantizacion y empaquetado, la unica informacion solida es la precision declarada W8A16 (pesos en 8 bits, activaciones en 16 bits) con una estrategia denominada Global8 aplicada por el compilador de Xylolabs. No se han publicado detalles sobre el dataset de calibracion, el metodo de cuantizacion (por ejemplo GPTQ, AWQ o una tecnica propia), ni sobre el numero de tokens de entrenamiento del modelo original. Tampoco hay informacion sobre RLHF, DPO u otras fases de ajuste por preferencias en el material proporcionado.

## Capacidades
- Generacion de texto autoregresiva en tareas de lenguaje natural, heredada del decodificador de texto de google/gemma-4-E4B.
- Capacidad multilingue declarada con etiquetas para ingles, coreano y uso multilingue general.
- Ejecucion offline sobre tarjetas NPU PCIe mediante el runtime npu40-rt, una vez que el layout de contenedor sea convertido.
- Modo de cuantizacion mixta W8A16 pensado para reducir el footprint de memoria y acelerar la inferencia en hardware NPU.
- Capacidades de tool calling, agentes, vision, audio o razonamiento multiturno: no disponibles en la informacion proporcionada (este paquete solo incluye el decodificador de texto).

## Casos de uso
- Despliegue de generacion de texto en tarjetas NPU PCIe dedicadas: el paquete esta compilado especificamente con xylo-npu-compiler y se carga con npu40-rt, por lo que encaja en despliegues que necesitan inferencia de texto fuera de GPUs NVIDIA/AMD.
- Prototipado de inferencia en entornos con presupuesto de memoria reducido: la cuantizacion W8A16 Global8 reduce el peso de los archivos a 8.28 GB, facilitando el alojamiento en tarjetas NPU con memoria limitada.
- Aplicaciones de generacion de texto en ingles y coreano: el modelo declara soporte para estos dos idiomas y uso multilingue, lo que lo hace util en productos con audiencia coreana.
- Generacion de texto embebida en entornos controlados: el runtime npu40-rt y el formato n40pack permiten empaquetar la inferencia en dispositivos definidos dentro del ecosistema Xylolabs.
- Investigacion sobre cuantizacion W8A16 y compilacion para aceleradores NPU: el paquete sirve como referencia para estudiar el esquema Global8 y el flujo de compilacion del xylo-npu-compiler.
- Evaluacion comparativa de rendimiento entre NPU y GPU para decodificadores Gemma 4: al mantener la misma arquitectura que google/gemma-4-E4B, permite medir el impacto de la cuantizacion W8A16 frente al modelo en su precision original.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no se dispone de una cifra oficial. El archivo de pesos ocupa 8.28 GB en W8A16 Global8, por lo que el requisito de memoria del dispositivo debe estar en ese orden o superior, sin que la model card especifique el margen exacto.
- GPU recomendadas: no aplica; el paquete esta compilado exclusivamente para tarjetas NPU PCIe con el runtime npu40-rt.
- Compatibilidad con GPU consumer: no disponible; el formato n40pack no esta pensado para GPUs NVIDIA/AMD convencionales.
- Opciones de despliegue: runtime npu40-rt de Xylolabs (previa conversion del layout de contenedor, segun advierte la model card). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-NPU40 | no disponible | no disponible | n40pack (W8A16) | propietaria xylolabs-1.0 (archivos) / Apache 2.0 (modelo base) | Hugging Face |
| google/gemma-4-E4B | no disponible | no disponible | safetensors (original) | Apache 2.0 | Hugging Face |
| Alternativas NPU cuantizadas de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa posible con los datos disponibles es frente a google/gemma-4-E4B: el paquete Xylolabs anade la compilacion exclusiva para NPU PCIe y una cuantizacion W8A16, a cambio de una licencia propietaria sobre los archivos compilados y una dependencia del runtime npu40-rt. No se han encontrado en la informacion proporcionada otros modelos cuantizados y compilados para NPU de categorias comparables.

## Limitaciones y advertencias
- El layout de contenedor es la version anterior: segun la model card, npu40-rt solo podra cargar los archivos cuando copias convertidas los sustituyan, lo que impedira el uso inmediato con el runtime actual.
- La licencia xylolabs-proprietary-1.0 se aplica a los archivos compilados y a los textos, por lo que el uso comercial debe revisarse contra ese documento, no contra la Apache 2.0 del modelo base.
- El paquete incluye unicamente el decodificador de texto; no hay capacidades multimodales ni de audio en la informacion disponible.
- No se documentan datos sobre sesgos, riesgo de alucinacion, calidad de la cuantizacion W8A16 frente al modelo original ni degradacion por idioma.
- No hay resultados de benchmarks publicados, por lo que no es posible validar la perdida de calidad derivada de la cuantizacion Global8.
- El repositorio figura con 0 descargas y 0 likes en la fecha de esta ficha, lo que indica que el paquete no ha sido todavia evaluado publicamente.
- Dependencia de un runtime y un compilador propietarios (npu40-rt y xylo-npu-compiler); no se documenta soporte para pipelines estandar como transformers, vLLM o llama.cpp.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-NPU40
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Revision del modelo base usada: https://huggingface.co/google/gemma-4-E4B/tree/11b8250ef59eb3ebc5dae7b21144d7b84f2c06dd
- Compilador NPU: https://github.com/XylolabsInc/xylo-npu-compiler
- Repositorio con recursos de marca y referencia: https://github.com/XylolabsInc/tensix-bfp-gptq
