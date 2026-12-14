# wuke2024/lss-foraminal-ordinal-grading-models

## Resumen

El repositorio `wuke2024/lss-foraminal-ordinal-grading-models` contiene una coleccion de checkpoints para clasificacion ordinal en cuatro grados de estenosis foraminal lumbar, definida sobre regiones sagitales T2 ponderadas en resonancia magnetica delimitadas por expertos. Lo publica Wuke Peng (ORCID 0009-0003-5791-3783) como material asociado al estudio "Ordinal supervision and fixed DeiT fusion for four-grade lumbar foraminal stenosis classification in expert-defined sagittal T2-weighted MRI regions". No es un modelo de lenguaje ni un modelo generativo: es un conjunto de pesos de vision por computador de uso clinico-investigador.

El repositorio se organiza en colecciones versionadas. La version v2.0.0 contiene 40 checkpoints de referencia retenidos, procedentes de ocho familias de ramas y cinco folds. La version v2.1.0 anade 105 registros de protocolo que se corresponden con 104 exportaciones de checkpoints en formato tensor-only, cubriendo semillas repetidas, inicializacion emparejada de umbrales, sensibilidad a aumentacion de datos y un comparador historico CORN. No se generan nuevos modelos de fusion ajustados en esta segunda coleccion.

La relevancia actual del repositorio es metodologica: documenta supervision ordinal, fusion fija DeiT y exportacion estricta de tensores con verificacion de identidad en CPU, ademas de un manifiesto con hashes de origen y exportacion. El autor advierte explicitamente de que la validacion externa y los estudios de lectores siguen siendo necesarios antes de cualquier uso clinico, y de que las comparaciones de roundtrip en CPU no constituyen paridad de inferencia sobre imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible con detalle; el autor menciona fusion fija DeiT y familias de ramas ConvNeXt (ConvNeXt-Tiny en los exports CORN), sin especificar la arquitectura completa |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | No disponible; se exportan tensores sin cuantizar |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | No disponible; el autor indica que se conservan licencias por version y que la coleccion adicional incluye la licencia de la release de referencia |
| Formato de pesos | Tensores PyTorch en formato tensor-only (checkpoints de estado); no se indica safetensors ni GGUF |
| Tamano del repositorio | 10,8 GB |
| Tarea | Clasificacion ordinal en cuatro grados de estenosis foraminal lumbar |
| Modalidad de entrada | ROI sagitales T2 ponderadas en MRI, definidas por expertos |
| DOI del modelo | 10.57967/hf/9761 (archivo historico Protocol V3) |
| DOI del dataset | 10.17632/rgb77xm3jf.4 |

## Arquitectura y entrenamiento

La arquitectura exacta no se detalla en la informacion disponible. El autor describe una fusion fija DeiT aplicada sobre ramas de clasificacion ordinal, con ocho familias de ramas en la coleccion de referencia y cinco folds. Los cinco exports historicos ConvNeXt-CORN emplean una arquitectura ConvNeXt-Tiny de tres salidas con decodificador de probabilidad condicional, que debe construirse antes de cargar el estado de forma estricta; el helper de compatibilidad verifica 182 claves de tensor en un export publico CORN y comprueba el decodificador sobre logits sinteticos.

El entrenamiento se plantea como clasificacion ordinal con supervision ordinal y umbrales iniciales ajustables. La coleccion v2.1.0 documenta experimentos con semillas repetidas, inicializacion emparejada de umbrales, sensibilidad a aumentacion y el comparador historico CORN. El autor senala que un espaciado inicial de umbrales mas amplio mejoro el recall de grados intermedios en un experimento emparejado, a costa de un recall menor en Normal y Severe. No se especifican en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO, lo cual es esperable al no tratarse de un modelo de lenguaje.

## Capacidades

- Clasificacion ordinal en cuatro grados de estenosis foraminal lumbar a partir de ROI sagitales T2 definidas por expertos.
- Fusion fija DeiT sobre multiples ramas de clasificacion, con ocho familias de ramas en la coleccion de referencia.
- Checkpoints organizados por fold y semilla, lo que permite reproducir y comparar variantes del protocolo.
- Exportacion estricta de estado de tensores con verificacion de identidad mediante roundtrip en CPU.
- Manifiesto versionado con hashes de origen y exportacion y mapeo exacto de fold, semilla y condicion.
- Compatibilidad de carga para los cinco exports ConvNeXt-CORN mediante constructor y decodificador dedicados.
- No soporta tool calling, function calling, agentes, razonamiento multi-step, capacidades multilingues, thinking mode, vision general, audio ni generacion de texto.

## Casos de uso

- Investigacion en clasificacion ordinal medica: permite reproducir el protocolo del estudio con los 40 checkpoints de referencia y comparar familias de ramas y folds bajo una misma particion.
- Analisis de sensibilidad a aumentacion de datos: la coleccion v2.1.0 incluye exports de sensibilidad que permiten medir como varia el rendimiento al modificar el pipeline de aumentacion.
- Estudio de inicializacion de umbrales: los experimentos de inicializacion emparejada de umbrales permiten analizar el compromiso entre recall de grados intermedios y recall de Normal y Severe.
- Comparacion con el metodo CORN: los cinco exports ConvNeXt-CORN y su decodificador de probabilidad condicional sirven como base historica de comparacion frente a la fusion DeiT.
- Auditoria de reproducibilidad: el manifiesto con hashes y el mapeo fold/semilla/condicion facilitan verificar que un checkpoint concreto corresponde a una ejecucion declarada.
- Desarrollo de herramientas de carga: el helper de compatibilidad y el registro de QA permiten integrar los checkpoints en pipelines de investigacion con carga estricta de estado.
- Validacion metodologica previa a estudios clinicos: el repositorio sirve como punto de partida para disenar validacion externa y estudios de lectores, tal como recomienda el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye tablas de metricas en la model card; solo menciona cualitativamente que un espaciado inicial de umbrales mas amplio mejoro el recall de grados intermedios en un experimento emparejado, con menor recall en Normal y Severe.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 10,8 GB, pero incluye 40 checkpoints de referencia y 104 archivos de pesos adicionales, por lo que el peso de un unico modelo es muy inferior.
- GPU recomendadas: no disponible. Al tratarse de una arquitectura de vision basada en ConvNeXt-Tiny y ramas DeiT, es previsible que quepa en GPU de consumo, pero el autor no publica requisitos.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: carga mediante PyTorch con el constructor de arquitectura correspondiente; para los exports ConvNeXt-CORN se requiere el constructor y decodificador dedicados del helper de compatibilidad. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de clasificacion de estenosis foraminal ni con arquitecturas de referencia mas alla del comparador historico CORN incluido en el propio repositorio.

## Limitaciones y advertencias

- El autor advierte de que la validacion externa y los estudios de lectores siguen siendo necesarios antes de cualquier uso clinico.
- Los datos proceden de una unica cohorte, lo que limita la generalizacion a otras poblaciones, equipos y protocolos de adquisicion.
- Las comparaciones de roundtrip en CPU verifican identidad de tensores, pero no constituyen paridad de inferencia sobre imagen, validacion externa, reentrenamiento historico ni evaluacion clinica.
- El espaciado inicial de umbrales mas amplio mejoro el recall de grados intermedios a costa de menor recall en Normal y Severe, lo que implica un compromiso explicito entre clases.
- La licencia no esta disponible de forma explicita en la informacion proporcionada; el autor indica que se conservan licencias por version, por lo que debe consultarse antes de cualquier uso comercial.
- Los cinco exports ConvNeXt-CORN requieren construir la arquitectura correcta antes de la carga estricta de estado; una carga incorrecta puede fallar o producir resultados invalidos.
- El DOI 10.57967/hf/9761 identifica un archivo historico Protocol V3 y no debe reasignarse a la coleccion adicional.
- No es un modelo de lenguaje: no admite prompts en lenguaje natural, tool calling ni generacion de texto, por lo que no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- Riesgo de sesgo y de alucinacion: no documentado en la informacion disponible; en un contexto medico, cualquier salida debe interpretarse como senal de investigacion y no como diagnostico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wuke2024/lss-foraminal-ordinal-grading-models
- Coleccion de referencia v2.0.0: https://huggingface.co/wuke2024/lss-foraminal-ordinal-grading-models/tree/b72096c01be87ce67f22d16a30802fe0733dec92/v2.0.0
- Coleccion de experimentos adicionales v2.1.0: https://huggingface.co/wuke2024/lss-foraminal-ordinal-grading-models/tree/v2.1.0/v2.1.0
- Codigo y salidas guardadas: https://github.com/pengwuke/lss-foraminal-ordinal-grading/releases/tag/v2.1.0
- Guia de carga ConvNeXt-CORN: https://huggingface.co/wuke2024/lss-foraminal-ordinal-grading-models/blob/main/compatibility/20261105/README.md
- Cargador CPU ConvNeXt-CORN: https://huggingface.co/wuke2024/lss-foraminal-ordinal-grading-models/blob/main/compatibility/20261105/corn_compatibility.py
- Registro de verificacion: https://huggingface.co/wuke2024/lss-foraminal-ordinal-grading-models/blob/main/compatibility/20261105/COMPATIBILITY_QA.json
- DOI del modelo: https://doi.org/10.57967/hf/9761
- DOI del dataset: https://doi.org/10.17632/rgb77xm3jf.4
