# Roland2531/llama.cpp-ROCmFPX-gfx1201-Windows-x64

## Resumen

ROCmFPX Runtime for Windows gfx1201 es un binario de inferencia para Windows x64 que permite ejecutar modelos GGUF cuantizados con el formato ROCmFPX sobre GPUs AMD RDNA4, en concreto la Radeon RX 9070 (arquitectura `gfx1201`). No es un modelo de lenguaje en si, sino un runtime derivado de llama.cpp que integra el soporte ROCmFPX y las optimizaciones RDNA-Boosts, empaquetado con las DLL de ROCm 10.2 y las dependencias necesarias para su despliegue en Windows.

El repositorio tiene un tamano de 2,7 GB y se distribuye en multiples versiones (desde 20261021-01 hasta 20261126-r365-r2), cada una con su propio esquema de archivos y notas de validacion. La version mas reciente anade soporte para modelos Bonsai/Prism, eleccion de herramienta con nombre (named tool choice) y actualiza el runtime a ROCm 10.2. Los pesos del modelo se descargan por separado desde el repositorio hermano `Ornith-1.5-9B-uncensored-ROCmI4-Q6IO-A8`.

Su relevancia radica en que cubre un nicho poco atendido: inferencia local de modelos GGUF cuantizados en GPUs AMD RDNA4 bajo Windows, con soporte de gramaticas nativas para tool calling. Es un proyecto comunitario y experimental, validado unicamente en RX 9070/gfx1201.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Runtime de inferencia basado en llama.cpp (no es un modelo) |
| Parametros totales | no disponible (depende del modelo GGUF cargado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo y de la configuracion del runtime) |
| Tipos de cuantizacion | GGUF con formato ROCmFPX; el modelo de referencia usa Q6 IO + W4A8 |
| Idiomas soportados | no disponible |
| Licencia | MIT (codigo principal; dependencias y pesos con sus propias licencias) |
| Formato de pesos | GGUF (ROCmFPX); runtime en ZIP para Windows x64 |

## Arquitectura y entrenamiento

El componente distribuido es un runtime de inferencia, no un modelo entrenado. Se basa en llama.cpp e integra ROCmFPX (soporte para cuantizaciones GGUF especificas de ROCm) y RDNA-Boosts (optimizaciones para GPUs RDNA de AMD). El paquete incluye las DLL de ROCm 10.2, datos de librerias y archivos sidecar necesarios para ejecutar la inferencia sobre `gfx1201` en Windows x64.

La version 20261117-01 anade soporte para el modelo probado Q6 IO + W4A8, cache de prefijo corto/RAM, gramatica nativa de herramientas y opciones de ciclo de vida del proyector. La version 20261126-r365-r2 incorpora soporte Bonsai/Prism y named tool choice. No hay datos de entrenamiento porque no aplica: el runtime no se entrena, se compila y se valida contra modelos concretos.

## Capacidades

- Ejecucion de modelos GGUF cuantizados con formato ROCmFPX en GPUs AMD RDNA4 (`gfx1201`).
- Soporte de gramatica nativa para tool calling y function calling, con eleccion de herramienta por nombre en la version mas reciente.
- Cache de prefijo corto y en RAM para acelerar conversaciones multi-turno.
- Opciones de ciclo de vida del proyector (projector lifecycle) para modelos multimodales, aunque la integracion real de vision no esta validada.
- Soporte experimental de modelos Bonsai/Prism.
- Inferencia en Windows x64 mediante binarios precompilados con ROCm 10.2.
- No es un modelo de lenguaje: las capacidades de generacion, razonamiento, codigo o multilingues dependen del GGUF que se cargue.

## Casos de uso

- Inferencia local en estaciones de trabajo con AMD RX 9070: el runtime permite ejecutar modelos GGUF cuantizados en Windows sin depender de CUDA, usando ROCm 10.2 y las optimizaciones RDNA-Boosts para GPUs RDNA4.
- Agentes con tool calling en local: la gramatica nativa de herramientas y el named tool choice permiten construir agentes que invocan funciones de forma estructurada, siempre que el modelo cargado soporte el formato de herramientas esperado.
- Prototipado de pipelines de IA en Windows: al ser un ZIP autocontenido con DLL de ROCm, se puede desplegar en maquinas Windows x64 sin instalar el stack completo de ROCm, agilizando pruebas de concepto.
- Evaluacion de cuantizaciones ROCmFPX: el runtime sirve para comparar calidad y velocidad entre cuantizaciones Q6 IO, W4A8 y otras variantes ROCmFPX sobre el mismo modelo base.
- Chat multi-turno con cache de prefijo: la cache de prefijo corto/RAM reduce el coste de recalcular el contexto en conversaciones largas, util en asistentes locales.
- Investigacion sobre rendimiento en RDNA4: al integrar RDNA-Boosts, es una base para medir throughput y latencia de llama.cpp en `gfx1201` y comparar con builds estandar.
- Despliegue de modelos uncensored en local: el repositorio hermano `Ornith-1.5-9B-uncensored-ROCmI4-Q6IO-A8` esta pensado para ejecutarse con este runtime, orientado a entornos donde se requiere control total sobre el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que cada release declara su alcance de validacion, pero no incluye cifras de throughput, latencia ni calidad. Tampoco se aportan comparativas con builds estandar de llama.cpp.

## Requisitos de hardware

- GPU validada: AMD Radeon RX 9070 (arquitectura `gfx1201`, RDNA4). Otras GPUs y sistemas operativos no estan verificados.
- Sistema operativo: Windows x64 con driver AMD compatible y Microsoft Visual C++ x64 runtime.
- VRAM estimada: no disponible de forma generica; depende del modelo GGUF cargado. El modelo de referencia Q6 IO + W4A8 de 9B parametros requiere VRAM proporcional a su cuantizacion, pero no se publica una cifra concreta.
- GPU recomendadas: RX 9070 como unica validada. No hay datos para A100, H100 ni RTX 4090, que ademas no son el objetivo del runtime (ROCm sobre RDNA4).
- Cabe en GPU consumer: si, en RX 9070; no hay validacion en otras consumer.
- Opciones de despliegue: ZIP precompilado con binarios y DLL de ROCm 10.2; no se menciona integracion con vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. Este repositorio es un runtime de inferencia especifico para Windows y RDNA4, no un modelo, por lo que no hay comparativa directa con modelos de lenguaje. Como referencias del ecosistema cabria citar llama.cpp estandar (sin soporte ROCmFPX ni RDNA-Boosts) y builds de llama.cpp para ROCm en Linux, pero no se aportan datos comparativos en la informacion disponible.

## Limitaciones y advertencias

- Proyecto experimental y comunitario: no es un runtime oficial de AMD ni de llama.cpp.
- Validacion limitada a RX 9070 / gfx1201 en Windows x64; otras GPUs y sistemas operativos no estan verificados.
- Las releases tienen esquemas de archivo y interfaces de DLL distintos entre si; hay que mantener todos los archivos de la misma version juntos y los patch add-ons solo aplican a su version indicada.
- Un JSON de herramienta valido no garantiza instrucciones correctas: peticiones de redaccion exacta o de silencio pueden fallar.
- Las releases anteriores a 20261024-01 no aplican restricciones de enum de cadenas finitas en argumentos de herramientas etiquetadas; se requiere validacion en el host.
- La integracion real de vision, Viewer/audio y la coexistencia con contexto completo no estan validadas por las pruebas publicadas.
- La version mas reciente no es necesariamente una mejora universal de velocidad ni de calidad del modelo.
- Licencia MIT para el codigo principal, pero las dependencias incluidas y los pesos del modelo conservan sus propios terminos; revisar LICENSE, THIRD_PARTY_NOTICES.md y los directorios de licencias de cada paquete antes de uso comercial.
- Riesgo de alucinacion y sesgos: dependen del modelo GGUF cargado, no del runtime.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Roland2531/llama.cpp-ROCmFPX-gfx1201-Windows-x64
- Modelo de referencia: https://huggingface.co/Roland2531/Ornith-1.5-9B-uncensored-ROCmI4-Q6IO-A8
- RDNA-Boosts: https://github.com/stew675/llama-cpp-rdna-boosts
- llama.cpp: https://github.com/ggml-org/llama.cpp
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Licencia: https://huggingface.co/Roland2531/llama.cpp-ROCmFPX-gfx1201-Windows-x64/blob/main/LICENSE
- Avisos de terceros: https://huggingface.co/Roland2531/llama.cpp-ROCmFPX-gfx1201-Windows-x64/blob/main/THIRD_PARTY_NOTICES.md
