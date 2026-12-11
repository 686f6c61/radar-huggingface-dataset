# niconates/Huihui-Mistral-Large-4-1T-A52B-abliterated-GGUF

## Resumen

Huihui-Mistral-Large-4-1T-A52B-abliterated-GGUF es una version "abliterated" (es decir, con los mecanismos de rechazo y filtrado de seguridad atenuados mediante tecnicas de ablation) del modelo mistralai/Mistral-Large-4-1T-A52B, publicada por el usuario niconates y derivada del trabajo original de huihui-ai. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) de Mistral AI con un total de 1 billon de parametros (1T) y 52B parametros activos por token, segun indica la nomenclatura del propio nombre del modelo. La version aqui documentada se distribuye exclusivamente en formato GGUF, cuantizada, para su uso con llama.cpp.

El proceso de abliteration se realizo integramente sobre el modelo en formato GGUF utilizando la herramienta cvector-generator de llama.cpp, sin depender de Transformers. El objetivo declarado es eliminar o reducir los comportamientos de rechazo del modelo original, dando lugar a un modelo "uncensored" orientado a investigacion y entornos controlados. La model card advierte explicitamente de que no es apto para produccion ni para aplicaciones publicas sin supervision.

Es relevante ahora porque combina un modelo de escala frontier (1T parametros totales, 52B activos) con cuantizaciones extremas (UD-IQ1_M, UD-IQ2_XXS, UD-Q2_K_XL, entre otras) que permiten, en teoria, ejecutar un modelo de este tamano en hardware mas modesto, aunque el repo ocupa 380,4 GB. La discrepancia entre el dato de parametros reales de safetensors (6.455.033.856, es decir, ~6,4B) y la nomenclatura del nombre (1T-A52B) debe tenerse en cuenta: el dato de safetensors corresponde probablemente a un componente o a una parte del repo, no al total del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun nomenclatura del modelo base |
| Parametros totales | 1T (segun nombre del modelo); 6.455.033.856 (~6,4B) segun safetensors del repo |
| Parametros activos | 52B (segun nombre del modelo) |
| Longitud de contexto | 262.144 tokens (segun ejemplo de uso de la model card con `-c 262144`) |
| Tipos de cuantizacion | GGUF: UD-IQ1_M, UD-IQ1_S, UD-IQ2_XXS, UD-IQ3_XXS, UD-Q2_K_XL, UD-Q3_K_XL, entre otras |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizado) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts de Mistral AI, con 1T parametros totales y 52B parametros activos por token, segun la nomenclatura del modelo. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

La innovacion tecnica de esta version concreta es el proceso de abliteration: se identifican las direcciones en el espacio de activaciones asociadas al comportamiento de rechazo y se eliminan o atenuan mediante ablation, utilizando la herramienta cvector-generator de llama.cpp. El proceso se realizo directamente sobre el modelo en formato GGUF, sin pasar por Transformers. La model card menciona un parche (patch-unsloth-Q3) para las versiones de unsloth (UD-IQ1_M, UD-IQ1_S, UD-IQ2_XXS, UD-IQ3_XXS, UD-Q2_K_XL y UD-Q3_K_XL), en el que se sustituyen todos los pesos que requieren ablation por pesos cuantizados Q3_K, lo que altera el tamano de los pesos respecto al modelo original.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Mistral-Large.
- Capacidades multilingues en 38 idiomas, incluyendo espanol, ingles, frances, aleman, portugues, italiano, japones, coreano, ruso, chino, arabe, hindi, entre otros.
- Generacion de codigo y matematicas (capacidades tipicas del modelo base, no verificadas en la informacion disponible).
- Comportamiento "uncensored": ausencia o reduccion significativa de los mecanismos de rechazo ante peticiones que el modelo original rechazaria.
- Soporte de contexto largo: hasta 262.144 tokens segun el ejemplo de uso de la model card.
- No se dispone de informacion sobre tool calling, function calling, modo thinking, vision ni audio en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar como responde un modelo de gran escala cuando se eliminan sus capas de rechazo, util para analizar sesgos y comportamientos no deseados en entornos controlados.
- Evaluacion de tecnicas de abliteration: sirve como caso de estudio para comparar el efecto de distintas cuantizaciones (UD-IQ1_M, UD-Q2_K_XL, etc.) sobre el comportamiento del modelo tras la ablation.
- Generacion de texto creativo sin restricciones en entornos de investigacion: util para explorar generacion de narrativa o contenido que el modelo original filtraria, siempre con revision manual.
- Pruebas de robustez de pipelines de moderacion: al ser un modelo "uncensored", puede usarse para validar que los sistemas de filtrado posteriores detectan contenido sensible de forma fiable.
- Procesamiento de documentos largos: con 262.144 tokens de contexto, puede emplearse en tareas de resumen o analisis de documentos extensos en un entorno de laboratorio.
- Despliegue local con llama.cpp: gracias a las cuantizaciones extremas, permite experimentar con un modelo de gran escala en hardware limitado, aunque con requisitos de almacenamiento considerables (380,4 GB de repo).
- Traduccion y tareas multilingues en 38 idiomas en contextos de investigacion, aprovechando la cobertura idiomatica del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; depende de la cuantizacion elegida. Las cuantizaciones UD-IQ1_M y UD-IQ2_XXS reducen el peso, pero el repo completo ocupa 380,4 GB, por lo que el almacenamiento necesario es elevado.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del modelo base (1T totales, 52B activos), se requeririan GPUs de clase profesional (A100, H100) o configuraciones multi-GPU para las cuantizaciones mayores.
- Cabe en consumer GPU: no confirmado; las cuantizaciones mas agresivas (UD-IQ1_M, UD-IQ2_XXS) podrian acercarse a configuraciones de consumer de gama alta, pero no hay datos verificados.
- Opciones de despliegue: llama.cpp (recomendado por la model card, con la version mas reciente). Ejemplo: `llama-cli -m .../UD-Q2_K_XL/Mistral-Large-4-1T-A52B-UD-Q2_K_XL-00001-of-00009.gguf -c 262144`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Mistral-Large-4-1T-A52B-abliterated-GGUF | 1T totales / 52B activos (segun nombre) | 262.144 | MIT | GGUF | Version abliterated, uncensored |
| mistralai/Mistral-Large-4-1T-A52B | 1T totales / 52B activos | no disponible | no disponible | safetensors | Modelo base original, con filtrado de seguridad |
| unsloth/Mistral-Large-4-1T-A52B | 1T totales / 52B activos | no disponible | no disponible | GGUF (UD) | Cuantizaciones de referencia usadas como base para el parche |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El filtrado de seguridad esta significativamente reducido: el modelo puede generar contenido sensible, controvertido o inapropiado.
- No es apto para todas las audiencias: los resultados pueden ser inadecuados para entornos publicos, menores o aplicaciones que requieran alta seguridad.
- Responsabilidad legal y etica: el usuario debe asegurarse de que su uso cumple la legislacion local; el contenido generado puede conllevar riesgos legales o eticos.
- Uso recomendado solo para investigacion, pruebas o entornos controlados; evitar el uso directo en produccion o en aplicaciones comerciales de cara al publico.
- Se recomienda monitorizar las salidas en tiempo real y realizar revision manual cuando sea necesario.
- No hay garantias de seguridad por defecto: el modelo no ha pasado por una optimizacion de seguridad rigurosa.
- Discrepancia entre el numero de parametros del nombre (1T-A52B) y el dato de safetensors del repo (~6,4B): verificar antes de planificar el despliegue.
- El repo ocupa 380,4 GB, lo que exige almacenamiento considerable.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a los modelos de lenguaje de gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/niconates/Huihui-Mistral-Large-4-1T-A52B-abliterated-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B
- Version unsloth: https://huggingface.co/unsloth/Mistral-Large-4-1T-A52B
- Repo original huihui-ai: https://huggingface.co/huihui-ai/Huihui-Mistral-Large-4-1T-A52B-abliterated-GGUF
- README del parche unsloth: https://huggingface.co/huihui-ai/Huihui-Mistral-Large-4-1T-A52B-abliterated-GGUF/blob/main/patch-unsloth/README-patch-unsloth.md
- Herramienta cvector-generator (llama.cpp): https://github.com/ggml-org/llama.cpp/blob/master/tools/cvector-generator/README.md
- Releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- Ko-fi de huihui-ai: https://ko-fi.com/huihuiai
