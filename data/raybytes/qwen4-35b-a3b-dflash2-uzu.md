# RayBytes/Qwen4-35B-A3B-DFlash2-uzu

## Resumen

RayBytes/Qwen4-35B-A3B-DFlash2-uzu es un *speculator* (modelo borrador para decodificacion especulativa) derivado del draft DFlash2 de Inco para el modelo objetivo Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parametros totales y 3.000 millones activos. El repositorio no contiene el modelo generativo completo, sino un draft de 272.805.120 parametros (unos 273 millones) cuyas capas lineales se han cuantizado a 4 bits en formato de enteros MLX, con grupos de 64 y rotacion de Hadamard sobre filas y columnas.

La pieza diferencial es la integracion del selector de candidatos de DFlash2 como adaptador del speculator en bf16, junto con la captura de estados ocultos del modelo objetivo configurada como `target_hidden_reduction: next_layer_mix`. El resultado se empaqueta para el motor de inferencia uzu, en un fork especifico de RayBytes que ejecuta tanto el selector como esa captura de estados ocultos.

Su relevancia es practica: acelera la decodificacion del modelo objetivo sin modificar sus pesos. Segun la model card, sobre el benchmark de publicacion de Mirai decodifica alrededor de un 7% mas rapido que el speculator propio de Mirai-M (aproximadamente 160 frente a 149 tok/s), y entre un 8% y un 18% mas rapido en ejecuciones de contexto largo y decodificacion greedy sobre un Apple M5 Pro. La licencia es Apache-2.0, heredada del draft original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft de decodificacion especulativa (DFlash2) con selector de candidatos; capas lineales cuantizadas a 4 bits (enteros MLX) y adaptador selector en bf16 |
| Parametros totales | 272.805.120 (unos 273 M) |
| Parametros activos | no disponible (el modelo objetivo Qwen4-35B-A3B es MoE con 3 B activos; el draft no declara activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (enteros MLX, grupos de 64, rotacion de Hadamard en filas y columnas) para capas lineales; bf16 para el adaptador del selector |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), mas `config.json` y `shapes.json` |

## Arquitectura y entrenamiento

El artefacto es un draft de decodificacion especulativa, no un modelo de lenguaje autonomo. Deriva del DFlash2 de Inco (`incoai/Qwen4-35B-A3B-DFlash2`), a su vez ajustado a partir del draft de RadixArk (`RadixArk/Qwen4-35B-A3B-Dflash2`). Sobre esa base, RayBytes aplica cuantizacion 4 bits a las capas lineales del draft con enteros MLX, grupos de 64 y rotacion de Hadamard sobre filas y columnas, una tecnica habitual para reducir el error de cuantizacion en pesos con valores atipicos.

La innovacion principal es el empaquetado del selector de candidatos de DFlash2 como adaptador bf16 del speculator, junto con la reduccion de estados ocultos del objetivo mediante `next_layer_mix`, que reproduce la captura con la que se entreno el draft. El arbol de especulacion se describe en `shapes.json`: 8 nodos, 16 candidatos por posicion y 4 hijos por nodo. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre Qwen4-35B-A3B: propone multiples continuaciones por paso que el modelo objetivo verifica en paralelo.
- Seleccion de candidatos mediante el adaptador DFlash2 en bf16, que filtra el arbol de propuestas antes de la verificacion.
- Captura de estados ocultos del objetivo con `next_layer_mix`, necesaria para alinear las propuestas del draft con la representacion interna del modelo grande.
- Arbol de especulacion configurable segun `shapes.json` (8 nodos, 16 candidatos por posicion, 4 hijos por nodo).
- Integracion con el motor uzu mediante el fork `RayBytes/uzu`, que implementa el selector y la captura de estados ocultos.
- Compatibilidad declarada con el modelo objetivo `trymirai/Qwen4-35B-A3B-M`.
- No es un modelo de chat, codigo, vision ni tool calling por si mismo: no genera respuestas finales de forma autonoma.

## Casos de uso

- Aceleracion de inferencia en produccion: desplegar Qwen4-35B-A3B-M con este speculator en uzu para elevar el throughput de decodificacion en torno a un 7% respecto al speculator propio de Mirai-M, reduciendo coste por token servido.
- Servicio de chat interactivo de baja latencia: la decodificacion especulativa reduce el tiempo entre tokens, lo que mejora la percepcion de fluidez en conversaciones multi-turno con el modelo objetivo.
- Generacion de codigo en pipelines de CI/CD: al acelerar la decodificacion greedy, encaja en tareas de completado y generacion de parches donde prima el throughput y no la creatividad del muestreo.
- Procesamiento de contexto largo: la model card reporta entre un 8% y un 18% de mejora en contexto largo sobre Apple M5 Pro, util para resumir documentos extensos o analizar repositorios completos con el modelo objetivo.
- Inferencia en estaciones de trabajo Apple Silicon: el formato de cuantizacion con enteros MLX y las pruebas sobre M5 Pro lo orientan a despliegues locales en hardware de Apple.
- Evaluacion comparativa de tecnicas de especulacion: sirve como referencia reproducible para medir el impacto del selector DFlash2 y de la captura `next_layer_mix` frente a otros drafts.
- Investigacion en decodificacion especulativa: el repositorio expone configuracion y estructura del arbol, lo que facilita experimentar con formas de arbol y tamanos de candidatos.

## Benchmarks y rendimiento

| Escenario | Este speculator | Speculator de Mirai-M | Mejora |
|---|---|---|---|
| Benchmark de publicacion de Mirai | ~160 tok/s | ~149 tok/s | ~7% |
| Apple M5 Pro, contexto largo | no disponible | no disponible | 8-18% |
| Apple M5 Pro, greedy | no disponible | no disponible | 8-18% |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores miden velocidad de decodificacion, no calidad del modelo objetivo.

## Requisitos de hardware

- VRAM estimada para el draft: el repositorio ocupa 0,4 GB, por lo que el speculator en si requiere menos de 1 GB adicional sobre el modelo objetivo.
- El coste dominante es el modelo objetivo Qwen4-35B-A3B (35 B totales, 3 B activos); el draft no altera ese requisito, solo anade una fraccion minima.
- GPU recomendadas: no disponibles en la informacion proporcionada. Las mediciones publicadas se hicieron sobre Apple M5 Pro, lo que sugiere soporte prioritario para Apple Silicon.
- Cabe en GPU de consumo junto al modelo objetivo solo si este ultimo cabe; el draft por si solo es trivial en cualquier GPU moderna.
- Despliegue: exclusivamente mediante el fork `RayBytes/uzu` (script `scripts/inco-dflash2/setup.sh`), que coloca la carpeta como `speculator/` de un modelo. No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Throughput: aproximadamente 160 tok/s frente a 149 tok/s del speculator de Mirai-M en el benchmark de referencia; latencia absoluta no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RayBytes/Qwen4-35B-A3B-DFlash2-uzu | 273 M (draft) | no disponible | Speculator 4-bit para uzu | Apache-2.0 | Hugging Face, 0 descargas |
| incoai/Qwen4-35B-A3B-DFlash2 | no disponible | no disponible | Draft DFlash2 original | Apache-2.0 (segun la card) | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | Draft base del que deriva el de Inco | no disponible | Hugging Face |
| Speculator propio de trymirai/Qwen4-35B-A3B-M | no disponible | no disponible | Speculator de referencia de Mirai | no disponible | Hugging Face |

La comparacion relevante es de velocidad, no de calidad: este artefacto mejora en torno a un 7% al speculator de Mirai-M en el benchmark de publicacion de este ultimo.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo Qwen4-35B-A3B y el fork de uzu no produce salidas utiles.
- Dependencia de un fork no oficial de uzu (`RayBytes/uzu`); el uzu upstream no ejecuta el selector ni la captura `next_layer_mix`.
- Compatibilidad declarada unicamente con `trymirai/Qwen4-35B-A3B-M`; su uso con otras variantes de Qwen4-35B-A3B no esta verificado.
- Las cifras de aceleracion (7%, 8-18%) provienen del autor y se midieron en escenarios concretos (benchmark de Mirai, Apple M5 Pro); no hay validacion independiente.
- Sin datos publicados de contexto maximo, idiomas ni comportamiento multilingue.
- Riesgo de alucinacion y sesgos: no evaluables directamente, ya que dependen del modelo objetivo, no del draft.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario muy limitados.
- Uso comercial permitido por Apache-2.0, pero conviene verificar las condiciones del modelo objetivo y del draft original de Inco y RadixArk antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RayBytes/Qwen4-35B-A3B-DFlash2-uzu
- Modelo base (draft de Inco): https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Draft original de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo Mirai: https://huggingface.co/trymirai/Qwen4-35B-A3B-M
- Fork de uzu: https://github.com/RayBytes/uzu
- Documentacion del fork: https://github.com/RayBytes/uzu/blob/main/docs/inco-dflash2.md
