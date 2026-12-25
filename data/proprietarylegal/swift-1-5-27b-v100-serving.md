# ProprietaryLegal/swift-1.5-27b-v100-serving

## Resumen

Swift 1.5 (familia Qwen3.8-27B) es un ajuste fino orientado a redaccion juridica desarrollado por UkisAI. La pagina de Hugging Face `ProprietaryLegal/swift-1.5-27b-v100-serving` no contiene pesos, sino una receta de despliegue publicada por PLI Labs (brazo de investigacion abierta de Proprietary Legal Intelligence) para servir el modelo sobre cuatro NVIDIA V100-SXM2 de 32 GB con la version 1.5.1 del wheel de 1Cat-vLLM. Resuelve un problema concreto de infraestructura: ejecutar un modelo de 27B en cuantizacion NVFP4 sobre GPUs Volta (SM70), arquitectura que no soporta las rutas nativas de atencion de las generaciones posteriores.

La relevancia actual del artefacto es doble. Por un lado, demuestra que un export oficial de ModelOpt en precision mixta (MLP en NVFP4 y atencion en FP8) carga sin conversion a traves de las rutas SM70 TurboMind de 1Cat-vLLM. Por otro, publica mediciones reproducibles con decodificacion especulativa (DFlash2): 247,7 tok/s tras un prompt de unos 12K tokens y 203,5 tok/s tras uno de unos 96K tokens, con 41,6 s hasta el primer token en el caso largo.

El autor reporta que, en seis tareas de redaccion de derecho de familia evaluadas a ciegas frente al documento presentado por el abogado, Swift empata en cuatro y gana en dos frente a Qwen3.8-27B, con un 52% menos de tokens de finalizacion y un 50% menos de tiempo de razonamiento. Un dato importante: la documentacion advierte de que el instalador, la lista de versiones y la seleccion de placa se anadieron el 24 y 25 de diciembre de 2026 y no han sido seguidas de un arranque real en las tarjetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8-27B), inferencia con decodificacion especulativa y rutas SM70 TurboMind |
| Parametros totales | 27B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible de forma explicita; se reportan mediciones con prompts de ~12K y ~96K tokens |
| Tipos de cuantizacion | NVFP4 (MLP) y FP8 (atencion) mediante export mixto de ModelOpt |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (la model card remite ademas a la licencia de Swift que debe leerse antes de ejecutar `scripts/install.sh`) |
| Formato de pesos | Pesos en el repositorio `ukisai/Swift-1.5-Qwen3.8-27b-NVFP4` (revision `25482027`) y drafter `incoai/Qwen3.8-27B-DFlash2` (revision `dedf8df6`); el formato de fichero concreto no se indica |

## Arquitectura y entrenamiento

El modelo base es un Qwen3.8-27B ajustado por UkisAI para tareas legales. La arquitectura es de tipo transformer, servida con tensor parallelism de grado 4 dentro de una unica placa SXM2 con malla NVLink completa. El export de pesos emplea precision mixta: capas MLP en NVFP4 y atencion en FP8. El rendimiento se acelera con un drafter DFlash2 que actua como modelo de decodificacion especulativa y con las rutas TurboMind especificas para SM70 que incorpora el motor 1Cat-vLLM 1.5.1.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron etapas de RLHF, DPO u otros metodos de alineacion. Tampoco se describe la receta de ajuste fino que produjo Swift 1.5 a partir de Qwen3.8-27B. La unica informacion sobre entrenamiento o especializacion es funcional: el modelo se evaluo en seis tareas de redaccion de derecho de familia frente a documentos presentados por abogados.

## Capacidades

- Generacion de texto orientada a redaccion juridica (derecho de familia como dominio evaluado).
- Eficiencia en razonamiento: el autor reporta un 52% menos de tokens de finalizacion y un 50% menos de tiempo de razonamiento frente a Qwen3.8-27B en las tareas evaluadas.
- Gestion de prompts largos: mediciones reportadas con prompts de aproximadamente 12K y 96K tokens.
- Inferencia acelerada mediante decodificacion especulativa con drafter DFlash2.
- Servicio compatible con la API OpenAI de vLLM (`/v1/chat/completions`) y endpoint de diagnostico `GET /v1/sm70/acceleration`.
- Soporte de tool calling, modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Redaccion de borradores juridicos: el modelo se evaluo precisamente en tareas de derecho de familia comparadas con el documento finalmente presentado por el abogado; su menor consumo de tokens de razonamiento lo hace adecuado para generar borradores largos con coste de servicio reducido.
- Revision de contratos y escritos extensos: con prompts de hasta unos 96K tokens y 203,5 tok/s de decodificacion sostenida, puede procesar expedientes completos en una sola pasada.
- Despliegue sobre infraestructura legada de GPU: organizaciones con granjas de V100-SXM2 de 32 GB pueden servir un modelo de 27B en NVFP4 sin migrar a hardware Ampere o posterior, gracias a las rutas SM70 TurboMind de 1Cat-vLLM.
- Integracion en flujos de recuperacion y validacion: PLI describe sus sistemas como combinaciones de retrieval, flujos por etapas, validacion y revision del abogado; el modelo encaja como motor generativo del tramo entre recuperacion y revision humana.
- Servicio interno con API compatible OpenAI: el lanzador expone un endpoint `/v1/chat/completions`, de modo que aplicaciones existentes que hablen con la API de OpenAI pueden apuntar al servidor local sin cambios de cliente.
- Evaluacion comparativa de ajustes finos: la receta incluye un procedimiento A/B reproducible contra el baseline `Qwen3.8-27B-QUASAR-NVFP4` con argumentos de lanzamiento identicos, util para equipos que contrastan checkpoints de dominio sobre el mismo stack.
- Bank de pruebas de rendimiento en Volta: la configuracion medida (180 W y 1477 MHz) sirve como referencia para validar throughput y latencia en placas SXM2 con NVLink.

## Benchmarks y rendimiento

| Metrica (octubre de 2026, una peticion cada vez) | Valor |
|---|---|
| Escritura tras prompt de ~12K tokens | 247,7 tok/s |
| Escritura tras prompt de ~96K tokens | 203,5 tok/s |
| Primer token tras prompt de ~96K tokens | 41,6 s |
| Decodificacion a ~12K tokens frente a Qwen3.8-27B NVFP4 | 247,7 vs 247,9 tok/s |
| Tiempo en ruta critica | -34% a -59% (media -49%) en las cuatro tareas ejecutadas sobre hardware identico |
| Tokens de finalizacion | -52% frente a Qwen3.8-27B |
| Tiempo de razonamiento | -50% frente a Qwen3.8-27B |
| Calidad en seis tareas de redaccion de derecho de familia (evaluacion ciega) | 4 empates, 2 victorias, 0 derrotas frente a Qwen3.8-27B |

Condiciones de medida: cuatro V100-SXM2 de 32 GB a 180 W y 1477 MHz, prompts sinteticos. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- GPU: 4x NVIDIA V100-SXM2-32GB en una misma placa SXM2 con malla NVLink completa; tensor parallel 4 obligatoriamente dentro de una sola placa (el trafico entre placas va por PCIe).
- No cabe en GPU de consumo; no hay datos de ejecucion en un numero menor de aceleradores.
- Software: Linux x86_64, CPython 3.12, GLIBC >= 2.38, toolkit CUDA 12.8 (CUDA 13 no compila para V100) y compilador C++.
- Driver NVIDIA: rama 570 (570.124.06 o superior) o 580 (probado 580.173.02); la rama 590 y posteriores ya no soportan V100.
- Motor: wheel 1Cat-vLLM 1.5.1 (ahora 1CatRT), commit `589a5d1e1a9ea7c42d533eed724a7d67c5f1779d`, sha256 `757f2200ba6bd20f7e3e5c8fc68c7e05461df6d284baf676ac0c16ce19434959`.
- Descarga total del instalador: aproximadamente 35 GB, con verificacion por checksums en `scripts/models.sha256`.
- Arranque: primera vez unos 3,5 minutos (compilacion de kernels TileLang); con cache en caliente, unos 2 minutos.
- Latencia observada: 41,6 s hasta el primer token con prompt de ~96K tokens; throughput de decodificacion 247,7 tok/s (~12K) y 203,5 tok/s (~96K).
- Opciones de despliegue adicionales (llama.cpp, Ollama, TGI): no disponibles en la informacion proporcionada; la receta documentada es vLLM via 1Cat-vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento comparado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift 1.5 (Qwen3.8-27B fine-tune) | 27B | no disponible (medido a ~12K y ~96K) | 247,7 tok/s (~12K); 4 empates y 2 victorias en 6 tareas legales; -52% tokens y -49% tiempo en ruta critica | Apache 2.0 (y licencia Swift adicional) | Pesos en `ukisai/Swift-1.5-Qwen3.8-27b-NVFP4`; receta en este repo |
| Qwen3.8-27B NVFP4 (baseline QUASAR) | 27B | no disponible | 247,9 tok/s (~12K); referencia de calidad en el A/B | no disponible | `QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4` en Hugging Face |
| Drafter DFlash2 (Qwen3.8-27B-DFlash2) | no disponible | no disponible | Drafter de decodificacion especulativa para Swift | no disponible | `incoai/Qwen3.8-27B-DFlash2` en Hugging Face |

## Limitaciones y advertencias

- La receta no ha sido verificada de extremo a extremo: el instalador, la lista de versiones y la eleccion de placa se anadieron el 24 y 25 de diciembre de 2026 y no consta un arranque posterior en las tarjetas.
- La evaluacion de calidad se limita a seis tareas de derecho de familia con evaluacion ciega frente al documento presentado por el abogado; no hay benchmarks estandar publicados ni evaluacion en otros dominios.
- Dependencia estricta de hardware y software: solo V100 (SM70) con NVLink en la misma placa, driver 570/580 (la rama 590 elimina el soporte a V100) y CUDA 12.8; CUDA 13 no compila.
- Riesgo de alucinacion: no se ha publicado ningun estudio de tasa de alucinacion ni mecanismo de mitigacion; en salida juridica esto exige revision por abogado antes de uso profesional.
- Idiomas soportados no disponibles; el ajuste fino y las pruebas se documentan sobre tareas en el contexto del autor, sin lista de idiomas.
- Sesgos conocidos: no disponibles; no hay informacion sobre composicion del dataset de ajuste ni de preentrenamiento.
- Licencia: el repositorio declara Apache 2.0, pero la propia model card indica que debe leerse la licencia de Swift antes de ejecutar el instalador; conviene verificar compatibilidad antes de uso comercial.
- Rendimiento medido con prompts sinteticos y una sola peticion concurrente; no hay datos de throughput con batching ni de cargas multi-cliente.
- Eficiencia energetica: las mediciones se hicieron con las tarjetas limitadas a 180 W y 1477 MHz mediante `scripts/set_v100_limits.sh`; sin ese ajuste los numeros pueden diferir.

## Enlaces

- Pagina de Hugging Face de esta receta: https://huggingface.co/ProprietaryLegal/swift-1.5-27b-v100-serving
- Repositorio con el instalador: https://github.com/ProprietaryLegal/swift-1.5-v100
- Mediciones detalladas: `COMPARISON.md` dentro del repositorio anterior
- Pesos Swift 1.5: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b-NVFP4
- Drafter DFlash2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Baseline Qwen: https://huggingface.co/QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4
- Motor 1Cat-vLLM 1.5.1: https://github.com/1CatAI/1CatRT/releases/tag/v1.5.1
- PLI Labs: https://proprietarylegal.ai/labs.html
- Proprietary Legal Intelligence: https://proprietarylegal.ai
- Toolkit CUDA 12.8.1: https://developer.download.nvidia.com/compute/cuda/12.8.1/local_installers/cuda_12.8.1_570.124.06_linux.run
