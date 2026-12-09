# OutisLi/DPA4C-Paper

## Resumen

DPA4C es una familia de potenciales interatómicos de tipo red neuronal (machine learning interatomic potentials, MLIP) publicada en Hugging Face por el usuario OutisLi. No se trata de un modelo de lenguaje, sino de un conjunto de checkpoints de PyTorch entrenados para predecir energías y fuerzas de sistemas atómicos mediante un grafo de mensajes sobre descriptores atómicos. El repositorio contiene 35 modelos resultantes de la combinación de 5 tamaños (Nano, Mini, Neo, Air, Plus) y 7 configuraciones de entrenamiento (MatPES, OMat24, OMol25, Les-OMol25, Sog-OMol25, NLH-OMat24 y NLH-SiC), además de tres checkpoints adicionales para el caso SO2 y un dataset LMDB de dímeros de SiC.

La relevancia de esta publicación radica en la variedad de recetas de entrenamiento ofrecidas sobre una misma arquitectura, lo que permite comparar el efecto de distintos conjuntos de datos y de la inclusión de términos de largo alcance (long-range) sobre el rendimiento del potencial. Las variantes Les-OMol25 y Sog-OMol25 incorporan una red de carga latente con kernel de suma de gaussianas o de tipo les, mientras que el resto de configuraciones carecen de término de largo alcance. Los checkpoints se distribuyen como archivos `.pt` acompañados de un `.json` con la configuración de entrenamiento, lo que documenta la receta completa.

La información disponible no incluye datos sobre el número de parámetros, la longitud de contexto (concepto no aplicable a este tipo de modelos), los idiomas soportados ni la licencia. El tamaño del repositorio es de 0,1 GB y no registra descargas ni likes en el momento de la consulta. Los pesos están en formato PyTorch (`.pt`), no en safetensors ni GGUF, y el autor indica que las rutas del dataset en los JSON son marcadores de posición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de potencial interatómico (DPA4C), con presets por tamaño; variantes con término de largo alcance de carga latente |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplicable (modelo atómico, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch `.pt` (state_dict bajo la clave `model`); configuración en `.json` |

## Arquitectura y entrenamiento

La familia DPA4C se compone de cinco presets de tamaño (Nano, Mini, Neo, Air, Plus) definidos en el campo `model.preset` de cada configuración, con identificador `dpa4c-<size>-v20260911`. Cada checkpoint se entrega como un par formado por los pesos `.pt` y un `.json` con la receta de entrenamiento. Las variantes Les-OMol25 y Sog-OMol25 añaden un término `long_range` de tipo `latent_charge` con kernel `les` o `sog` (suma de gaussianas); las variantes MatPES, OMat24, OMol25, NLH-OMat24 y NLH-SiC carecen de dicho término. El state_dict expone claves como `model.Default.atomic_model.out_bias`, lo que sugiere una arquitectura con un módulo atómico por defecto y una cabeza de salida de sesgo.

Los tres checkpoints SO2 (DPA4-Mini-SO2, DPA4C-Nano-SO2 y DPA4C-Nano-SOG-SO2) se distribuyen solo como pesos, sin `.json` separado, con la configuración completa embebida en `_extra_state["model_params"]`, incluido un `type_map` de 118 elementos (H–Og). Los descriptores empleados son `dpa4` y `dpa4c` con radio de corte de 6,0 Å, y el entrenamiento alcanza los 445k pasos (DPA4-Mini-SO2) o 500k pasos (los dos Nano). No se especifican en la información disponible el número de tokens, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO, que por otra parte no son habituales en este dominio.

## Capacidades

- Predicción de energías y fuerzas de configuraciones atómicas (DFT-like) para sistemas materiales y moleculares.
- Cobertura de múltiples dominios de entrenamiento: materiales (MatPES, OMat24), moléculas (OMol25) y sistemas con largo alcance electrostático (Les-OMol25, Sog-OMol25).
- Modelado de largo alcance mediante red de carga latente con kernel les o suma de gaussianas en las variantes correspondientes.
- Soporte de un `type_map` de 118 elementos (H–Og) en los checkpoints SO2.
- Cinco tamaños de modelo para ajustar el compromiso entre coste computacional y precisión.
- Caso de estudio específico para dímeros de SiC con dataset DFT asociado (166 frames).
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio, por no ser un modelo de lenguaje.

## Casos de uso

- Simulación molecular de materiales: usar DPA4C-Plus-OMat24 o DPA4C-Air-OMat24 como potencial sustituto de DFT en dinámica molecular de sólidos, aprovechando el entrenamiento sobre el conjunto OMat24 para reproducir energías y fuerzas con coste muy inferior.
- Cribado de moléculas orgánicas: las variantes OMol25 (Neo, Air, Plus) permiten evaluar energías de sistemas moleculares en pipelines de descubrimiento de fármacos o catálisis, donde el coste de DFT sería prohibitivo.
- Sistemas con interacciones electrostáticas de largo alcance: las variantes Les-OMol25 y Sog-OMol25 incorporan la red de carga latente, adecuadas para sales fundidas, electrolitos o interfaces con carga neta.
- Estudio de superficies y defectos en semiconductores: la variante NLH-SiC, junto con el dataset `dimer.lmdb` de 166 frames de dímeros Si-C, sirve para validar y ajustar potenciales en el sistema SiC.
- Comparación de recetas de entrenamiento: los 35 checkpoints permiten evaluar de forma controlada el efecto del tamaño y del conjunto de datos sobre el error de energía y fuerza en un mismo sistema de prueba.
- Reproducción de experimentos: los `.json` documentan la receta de entrenamiento, de modo que un grupo puede reentrenar apuntando `training_data.systems` a sus propios datos y comparar con los pesos publicados.
- Integración en flujos de simulación atomística: los checkpoints `.pt` se cargan con `torch.load` y devuelven un `state_dict`, lo que facilita su uso en frameworks propios de dinámica molecular basados en PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio completo ocupa 0,1 GB, pero no se detalla el tamaño por checkpoint ni el coste de memoria en inferencia).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño del repositorio es plausible que los presets Nano y Mini quepan en GPUs de consumo, pero no se confirma en la información.
- Opciones de despliegue: carga directa vía PyTorch (`torch.load(path, map_location="cpu", weights_only=False)["model"]`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otras familias de potenciales interatómicos (por ejemplo, MACE, CHGNet, Orb o similares), ni datos de rendimiento que permitan establecer una comparación rigurosa.

## Limitaciones y advertencias

- No se especifica la licencia, por lo que el uso comercial queda sin autorización explícita hasta que el autor la declare.
- No hay información sobre sesgos, pero al ser modelos entrenados sobre conjuntos DFT concretos, su precisión fuera de la distribución de entrenamiento (composiciones, temperaturas o fases no cubiertas) puede degradarse de forma significativa.
- Riesgo de extrapolación incorrecta: los potenciales MLIP pueden producir energías y fuerzas no físicas en configuraciones alejadas de los datos de entrenamiento.
- Las rutas `training_data.systems` de los JSON son marcadores de posición (`/path/to/...`); reentrenar exige sustituirlas por datos propios.
- Los checkpoints SO2 no incluyen `.json` separado; la configuración debe extraerse de `_extra_state["model_params"]`.
- El dataset `dimer.lmdb` cubre únicamente 166 frames de dímeros de SiC, insuficiente para un entrenamiento general y pensado como caso de estudio.
- No se documentan límites de contexto ni idioma por no ser un modelo de lenguaje; cualquier expectativa en ese sentido es inaplicable.
- El repositorio no registra descargas ni likes, y no se han publicado resultados de benchmarks que permitan avalar el rendimiento frente a alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OutisLi/DPA4C-Paper
- No se han encontrado otros enlaces (papers, blogs, repositorios de código o demos) en la información disponible.
