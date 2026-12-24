# xThr45hx/G4_DGCO

## Resumen

G4_DGCO es un repositorio de artefactos compilados de forma anticipada (AOT) para la NPU del chip Tensor G4 de Google, publicados por el usuario xThr45hx. No contiene pesos de un modelo en el sentido habitual, sino contenedores de grafo DGC0 (DarWINN Graph Container), el formato que ejecuta el hardware, generados en el propio dispositivo con la pila de DarWINN (libLiteRtDispatch_GoogleTensor, Tachyon y VII_COMMAND).

El repositorio incluye una compilacion AOT de EmbeddingGemma-300M con secuencia de 256 tokens y un conjunto de micro-benchmarks de operadores individuales (`toy-ops/`) que cubren combinaciones de operador por cuantizacion (int8, int4, int2, ternaria, fp8 y fp16) para caracterizar cobertura, fusion, alineamiento y tiling en la NPU del G4.

Su relevancia es experimental: la model card corrige una afirmacion anterior y documenta que la compilacion en dispositivo y el despacho en NPU funcionan con salida coherente, con resultados posteriores en Tensor G6 (Gemma3-1B compilado en dispositivo, 228/228 nodos de prefill y 219/219 de decode en NPU) y en G4 con Gemma3-1B-it int4 mas Hadamard mediante el Tensor SDK beta. No se trata de un modelo de proposito general listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: artefactos DGC0 (grafos compilados AOT) para la NPU de Tensor G4 |
| Parametros totales | No disponible (los DGC0 incluidos corresponden a EmbeddingGemma-300M y a operadores sueltos) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (la compilacion de EmbeddingGemma-300M usa secuencia 256) |
| Tipos de cuantizacion | int8, int4, int2, ternaria, fp8 y fp16 en los micro-benchmarks de operadores |
| Idiomas soportados | No disponible |
| Licencia | other (artefactos derivados; los modelos de origen siguen bajo Gemma Terms of Use) |
| Formato de pesos | DGC0 (DarWINN Graph Container) |
| Tamano del repositorio | 0,8 GB |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

No hay entrenamiento implicado. El repositorio contiene artefactos compilados AOT: grafos DGC0 generados en dispositivo a partir de exportaciones de modelos de origen (EmbeddingGemma-300M y operadores individuales) y ejecutados mediante la pila de despacho de DarWINN sobre la NPU del Tensor G4. El directorio `toy-ops/` actua como mapa de micro-benchmarks por operador y cuantizacion, cubriendo cobertura de operadores, fusion, requisitos de tiling y alineamiento, y analisis de roofline.

La model card, corregida en diciembre de 2026, retira dos artefactos anteriores: un DGC0 de Bonsai int2 que despacha pero no es coherente y unos DGC0 "island" de Gemma3-1B procedentes de una exportacion defectuosa con salida incoherente. El estado corregido indica que la compilacion en dispositivo y el despacho en NPU producen salida coherente, con evidencia posterior en Tensor G6 (Gemma3-1B completo en NPU con el plugin compilador JIT de Google, sin root) y en G4 (Gemma3-1B-it int4 con Hadamard, verificado en Pixel 9 Pro XL con el Tensor SDK beta).

## Capacidades

- Ejecucion de grafos AOT en la NPU del Tensor G4 mediante el stack DarWINN.
- Embeddings de texto con EmbeddingGemma-300M compilado para secuencia de 256 tokens.
- Cobertura de operadores sueltos en int8, int4, int2, ternaria, fp8 y fp16 como referencia de micro-benchmark.
- No incluye generacion de texto de proposito general, tool calling, agentes, vision ni audio en este repositorio.
- No se documentan capacidades multilingues.

## Casos de uso

- Caracterizacion de la NPU del Tensor G4: los DGC0 de `toy-ops/` permiten medir coste por operador y por cuantizacion para decidir que capas conviene mantener en NPU.
- Evaluacion de cobertura de operadores: comparar que operaciones (int8, int4, int2, ternaria, fp8, fp16) despachan correctamente y con que requisitos de tiling y alineamiento.
- Generacion de embeddings en dispositivo: EmbeddingGemma-300M con secuencia 256 como base para busqueda semantica local en un Pixel con Tensor G4, sin salir del terminal.
- Analisis de roofline y fusion: usar los micro-benchmarks para estimar si el cuello de botella es memoria o computo antes de portar un modelo completo.
- Referencia de portabilidad entre generaciones: los artefactos G4 sirven como linea base al portar el mismo flujo a G3, G5 y G6, cuyas superficies de compilacion y despacho difieren.
- Reproduccion de experimentos de compilacion en dispositivo: validar un pipeline AOT completo (exportacion, compilacion, despacho) en hardware real antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta conteos de nodos del caso Gemma3-1B en Tensor G6 (prefill 228/228 y decode 219/219 en NPU), que no constituyen una comparativa de rendimiento.

## Requisitos de hardware

- Hardware objetivo: NPU del Google Tensor G4; la model card indica ejecucion sobre un Tensor G4 rooteado para cargar el DGC0.
- La documentacion posterior reporta ejecucion sin root como usuario de shell en Tensor G6 (Pixel 11) y verificacion en Pixel 9 Pro XL para Gemma3-1B-it int4.
- No aplica VRAM de GPU: la ejecucion es en NPU. No se publican cifras de memoria ni de huella del contenedor.
- Despliegue: pila DarWINN (`libLiteRtDispatch_GoogleTensor` -> Tachyon -> `VII_COMMAND`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No hay en la informacion proporcionada un conjunto comparable de artefactos DGC0 para otras generaciones de Tensor con cifras que permitan una comparativa cuantitativa. Como referencias del mismo ecosistema se citan `litert-community/Gemma3-1B-IT-Tensor-NPU` (int4 con Hadamard, G4) y los trabajos de `xThr45hx` para G5 y G6, pero sin datos de rendimiento publicados en esta ficha.

## Limitaciones y advertencias

- Artefactos experimentales ligados a hardware concreto (Tensor G4); no son portables a otras NPU sin recompilacion.
- La compilacion y el despacho dependen de la pila DarWINN y, segun la model card, de un dispositivo rooteado para el caso G4.
- Dos artefactos de versiones anteriores fueron retirados por producir salida incoherente; conviene verificar la coherencia de cualquier DGC0 antes de usarlo.
- Licencia "other": los artefactos son compilaciones derivadas y los modelos de origen (Gemma3-1B, EmbeddingGemma) siguen bajo Gemma Terms of Use, con las restricciones de uso comercial que ello implica.
- No se redistribuyen binarios propietarios de Google ni modelos de primera parte (AICore/Nano).
- Sin datos de idiomas, contexto, latencia ni evaluaciones de calidad; no hay evidencia publicada de sesgos o de tasas de alucinacion.
- El repositorio tiene 0 descargas y 0 likes, y el pipeline no esta declarado: no hay senales de mantenimiento ni de soporte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xThr45hx/G4_DGCO
- Tooling y documentacion: https://github.com/qbnasasn/Google-Tensor-Chips (carpeta `g4-pixel/`)
- Guia de portabilidad entre generaciones: `g4-pixel/PORTING_TENSOR_GENS.md` en el repositorio anterior (PR abierto #3)
- Runtime de NPU en Pixel: https://github.com/xThr45hx-npu/pixel-tensor-npu
- Gemma3-1B-IT para NPU de Tensor: https://huggingface.co/litert-community/Gemma3-1B-IT-Tensor-NPU
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Perfil del autor en Hugging Face: https://huggingface.co/xThr45hx
