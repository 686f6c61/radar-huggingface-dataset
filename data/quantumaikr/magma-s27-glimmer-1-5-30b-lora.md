# quantumaikr/MAGMA-S27-Glimmer-1.5-30B-LoRA

## Resumen

MAGMA-S27-Glimmer-1.5-30B-LoRA es un conjunto de seis adaptadores LoRA experimentales en formato GGUF para finalizacion de tareas en coreano, desarrollado por quantumaikr y derivado del modelo base meta-models/Muse-Glimmer-1.5-30B. Los adaptadores (identificados como 27001, 27002, 27003, 27101, 27102 y 27103) se distribuyen junto con los pesos continuados de la iteracion S19 y estan pensados para cargarse de uno en uno a escala 1.0 sobre el modelo base en llama.cpp.

El proyecto se orienta a la evaluacion de tecnicas de ajuste fino sobre un modelo de 30.000 millones de parametros, comparando dos regimenes de entrenamiento: supervision sobre respuesta final (270xx) y ejemplos estructurados adicionales (271xx). La relevancia actual es metodologica: publica de forma abierta un panel de evaluacion acotado y un lanzador reproducible para llama-server con API compatible con OpenAI, ademas de scripts de descarga e integridad por SHA-256.

Los resultados publicados no alcanzan el objetivo del 95% de tareas completadas (el mejor adaptador, 27103, obtiene 228/300) y el propio autor advierte que las mediciones se realizaron con una compilacion de inferencia hibrida separada, por lo que no debe asumirse equivalencia con llama.cpp. El modelo base no se incluye en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer del modelo base Muse-Glimmer 1.5 30B; rango 8, alfa 16, aplicado a proyecciones Q/V en los bloques 32, 34, 36 y 38 |
| Parametros totales | No disponible (el recuento del modelo base no se detalla en la informacion proporcionada; el nombre indica 30B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card; el lanzador admite `--context 2048` |
| Tipos de cuantizacion | El adaptador se distribuye en GGUF; el modelo base se descarga en IQ3_S (formato GGUF del repositorio AtomicChat) |
| Idiomas soportados | Coreano (ko) |
| Licencia | No disponible (se indica que el modelo base queda sujeto a las condiciones de su distribuidor original) |
| Formato de pesos | GGUF, LoRA (adaptadores PEFT/LoRA exportados a GGUF) |

## Arquitectura y entrenamiento

Se trata de seis adaptadores LoRA de rango 8 y alfa 16 aplicados a las proyecciones query y value de los bloques 32, 34, 36 y 38 del modelo base Muse-Glimmer 1.5 30B. Cada adaptador incluye los pesos continuados de la fase S19. La carga debe hacerse con un unico adaptador a escala 1.0, sin apilar el identificador 19001. El autor documenta que las pruebas de carga en CPU se realizaron con la revision 075e6c75d97b12089026c8cfa78256ae3ba183da de llama.cpp.

El entrenamiento se divide en dos grupos: los adaptadores 270xx emplean supervision sobre la respuesta final y los 271xx anaden ejemplos de entrenamiento estructurados. El lanzador selecciona por defecto el 27103 a partir del panel de evaluacion publicado. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Finalizacion de tareas en coreano: el ajuste se orienta a completar instrucciones de tarea en este idioma.
- Ejecucion mediante llama.cpp: los adaptadores se cargan sobre llama-server con API local compatible con OpenAI en `/v1`.
- Seleccion de adaptador: el lanzador permite elegir semilla (`--seed 27003`) y verificar el adaptador activo mediante el endpoint `/lora-adapters`.
- Control de recursos: opcion `--layers` para limitar capas en GPU y `--context` para ajustar la ventana de contexto.
- Verificacion de integridad: comprobacion de hashes SHA-256 del modelo base y del adaptador.
- Capacidades de razonamiento de multiples pasos, tool calling, vision, audio o matematica: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de tecnicas de LoRA sobre modelos de 30B: el conjunto publica seis variantes con dos regimenes de entrenamiento, lo que permite comparar supervision de respuesta final frente a ejemplos estructurados en un mismo panel de evaluacion.
- Investigacion en ajuste fino para coreano: los adaptadores sirven como referencia reproducible para experimentos de especializacion linguistica con llama.cpp.
- Pruebas de portabilidad de adaptadores GGUF: el lanzador y las instrucciones de descarga permiten ejecutar el modelo en otra maquina sin registrarse, verificando hashes de modelo base y adaptador.
- Integracion local con API compatible con OpenAI: llama-server expone `/v1`, lo que permite conectar el modelo con clientes y herramientas que ya hablan el protocolo OpenAI en un entorno sin red externa.
- Despliegue con restricciones de VRAM: la opcion `--layers 32 --context 2048` permite ejecutar el modelo de forma parcial en GPU cuando no hay memoria suficiente para cargar todas las capas.
- Comparacion de adaptadores en produccion experimental: el endpoint `/lora-adapters` facilita comprobar que adaptador esta activo y contrastar resultados entre semillas 270xx y 271xx.

## Benchmarks y rendimiento

| Adaptador | Tareas S27 (sobre 300) | Retenidas (sobre 118) |
|---|---:|---:|
| 27001 | 221 | 118 |
| 27002 | 222 | 118 |
| 27003 | 224 | 118 |
| 27101 | 219 | 118 |
| 27102 | 226 | 118 |
| 27103 (por defecto) | 228 | 118 |

El autor indica que ninguno de los dos grupos alcanzo el objetivo del 95% en tareas y que las puntuaciones se midieron con una compilacion de inferencia hibrida Hexa separada, por lo que el lanzador de llama.cpp puede producir salidas distintas. Las 118 tareas retenidas corresponden a las preguntas que el modelo base respondio correctamente en una muestra de 120.

## Requisitos de hardware

- VRAM estimada para el modelo base: aproximadamente 12 GB en cuantizacion IQ3_S, segun la descarga indicada en la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Ejecucion en GPU de consumo: no confirmada; el lanzador permite reducir carga en GPU con `--layers 32 --context 2048` cuando falta VRAM.
- Despliegue: llama.cpp (llama-server) con adaptadores LoRA GGUF; API compatible con OpenAI en `http://127.0.0.1:8080/v1`.
- Latencia y throughput: no disponibles.
- Nota: el recuento de parametros del modelo base no esta verificado y no debe usarse para inferir el tamano de pesos ni la VRAM.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros modelos comparables de la misma categoria, tamano o tarea.

## Limitaciones y advertencias

- El rendimiento en tareas no alcanza el objetivo del 95% declarado por el autor (mejor resultado: 228/300).
- Las puntuaciones se obtuvieron con una compilacion de inferencia hibrida Hexa distinta de llama.cpp; los resultados pueden variar en el lanzador portable.
- El autor recomienda verificar antes de confiar en decisiones numericas, reglas negadas y gestion de cancelaciones.
- Solo se documenta soporte para coreano; el comportamiento en otros idiomas no esta disponible.
- Debe cargarse un unico adaptador a escala 1.0; no se debe apilar el adaptador 19001.
- La licencia del adaptador no esta disponible y el modelo base se rige por las condiciones de su distribuidor original.
- Riesgo de alucinacion y sesgos conocidos: no disponibles en la informacion proporcionada.
- El modelo base no se distribuye en el repositorio y requiere una descarga adicional de unos 12 GB en la primera ejecucion.

## Enlaces

- Hugging Face: https://huggingface.co/quantumaikr/MAGMA-S27-Glimmer-1.5-30B-LoRA
- Detalles de entrenamiento y benchmarks: https://github.com/ailab-kr/magma/tree/490efdba95d397d1845f98ad7ceda4917a1690d8/benchmarks/glimmer/craft/results/lora27
- Releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- Modelo base en GGUF (AtomicChat, IQ3_S): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-GGUF/tree/b9bf6175d25bc2cbdda2bb2965ea1f9acb428845
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referencia indicada en la model card; sin URL directa en la informacion proporcionada)
