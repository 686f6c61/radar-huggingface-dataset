# SZLHOLDINGS/szl-nemo

## Resumen

szl-nemo es un listado de Hugging Face publicado por SZLHOLDINGS que, pese a su apariencia de ficha de modelo, no contiene ningun modelo de lenguaje ni checkpoint cargable. Se trata de un espejo historico de scripts y recibos (receipts) relacionados con la conformidad de recetas (recipe conformance) de SZL Holdings, etiquetado explicitamente por el autor como `not-a-checkpoint`. El repositorio tiene un tamano de 0.0 GB y no incluye pesos, artefactos de inferencia ni una ruta de carga cualificada.

El propio autor indica que el scorer historico (TF-IDF con regresion logistica) y su generador permanecen en cuarentena, y que no se recomienda `joblib.load`, reentrenamiento ni publicacion futura del scorer. La model card conserva evidencia historica de un experimento de clasificacion sobre 5.620 filas etiquetadas, pero aclara que el artefacto `model.joblib` esta ausente del espejo revisado, por lo que los resultados no son reproducibles.

Por tanto, esta ficha documenta un artefacto de software historico, no un modelo de IA generativa. No dispone de arquitectura transformer, parametros, contexto ni capacidades de generacion. Cualquier evaluacion como modelo de lenguaje carece de sentido con la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto historico de software; scorer TF-IDF + regresion logistica en cuarentena) |
| Parametros totales | no disponible (no es un modelo neuronal con pesos publicados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no hay pesos que cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (declarada para los archivos SZL del repositorio) |
| Formato de pesos | no disponible (el artefacto `model.joblib` esta ausente del espejo revisado; no hay safetensors ni GGUF) |

## Arquitectura y entrenamiento

No existe una arquitectura de red neuronal publicada en este repositorio. La model card describe un scorer historico basado en TF-IDF y regresion logistica, entrenado con scikit-learn `1.9.0` sobre un host Replit de 2 vCPU, con semilla `20260721`. El recibo de entrenamiento (`TRAINING_RECEIPT.json`) reporta 5.620 filas etiquetadas por el checker (2.638 conformes y 2.982 infractoras) con una division estratificada 80/20. La fidelidad reportada frente al rule checker es de 1.0, y el resultado sobre parafrasis no vistas es de 0.8333 con N=12, una muestra historica muy pequena.

El autor subraya que estos datos son resultados reportados en el recibo, no mediciones nuevas de calidad, ni una evaluacion de LLM, ni un benchmark de Nemotron. El digest nombrado `model.joblib` (`d3f0cd7bebbb73fedbc9a0f098148f46f5834bf9184b43cd29b07f286a77ff5b`) no establece una ruta de carga publicada, y el artefacto esta ausente del snapshot revisado. La documentacion actual del proyecto canonico menciona comprobaciones deterministas de doctrina R1-R5 y testigos de envolvente E1-E10, pero deben permanecer solo en codigo fuente hasta que se verifique una publicacion vinculada a la fuente.

## Capacidades

- No ofrece generacion de texto, razonamiento, codigo ni matematicas: no hay checkpoint generativo ni modelo de lenguaje.
- No soporta tool calling ni function calling: no existe runtime de inferencia publicado.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues declaradas.
- No dispone de modo thinking, vision ni audio.
- Unica funcion documentada: inspeccion de scripts historicos de conformidad de recetas y registros de recibos conservados en el repositorio.
- El scorer y el generador historicos estan en cuarentena y no deben cargarse.

## Casos de uso

- Auditoria de artefactos historicos: revisar los scripts y recibos conservados en el snapshot `56c429886bf5ea98826bf99b27313626d70f01cc` para reconstruir la trazabilidad de un experimento de conformidad de recetas.
- Verificacion de integridad documental: comparar hashes de registros y del artefacto nombrado para comprobar que coinciden con lo reportado, sin interpretarlos como autenticacion de autoria o correccion.
- Estudio de practicas de publicacion responsable: analizar como el autor declara cuarentena, ausencia de artefacto y limites de uso en la propia model card.
- Referencia para diseno de recibos de entrenamiento: usar el esquema de `TRAINING_RECEIPT.json` como ejemplo de documentacion de semilla, host, software y division de datos.
- Analisis de gobernanza de artefactos: examinar `PROMOTION_READINESS_AUDIT.json` para entender que comprobaciones se exigen antes de promover un artefacto.
- Formacion sobre riesgos de supply chain en Hugging Face: ilustrar como un listado con apariencia de modelo puede no contener pesos ni ruta de carga, y por que conviene verificar antes de integrar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico es el recibo historico del scorer, que no constituye un benchmark de modelo:

| Metrica reportada en el recibo | Valor | Alcance |
|---|---|---|
| Fidelidad frente al rule checker | 1.0 | Experimento historico de conformidad de recetas |
| Parafrasis no vistas | 0.8333 | N=12, muestra pequena |
| Filas etiquetadas por el checker | 5.620 | 2.638 conformes, 2.982 infractoras |
| Division | 80/20 estratificada | Semilla 20260721 |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay pesos ni checkpoint cargable.
- GPU recomendadas: no disponible; no existe runtime de inferencia publicado.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; el autor no establece ninguna ruta de carga aprobada.
- Latencia y throughput: no disponible; el autor no reclama latencias de 10 ms ni resultados comparativos.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables porque este repositorio no es un modelo de lenguaje ni un checkpoint de IA, sino un espejo historico de scripts y recibos. Compararlo con LLM, modelos de vision u otros artefactos de software carece de base tecnica con la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo: el autor lo etiqueta como `not-a-checkpoint`; no hay pesos, checkpoint generativo ni ruta `from_pretrained`.
- El scorer y el generador historicos estan en cuarentena; no se recomienda `joblib.load`, reentrenamiento ni publicacion futura del scorer.
- El artefacto `model.joblib` esta ausente del espejo revisado; los resultados del recibo no son reproducibles desde el snapshot.
- Los hashes identifican bytes de registros o artefactos nombrados, pero no autentican autoria, medicion ni correccion.
- La fidelidad de 1.0 y el 0.8333 sobre N=12 son contexto historico, no garantias de calidad actual.
- La observacion de un tag de Ollama en `BASE_MODEL_MANIFEST.json` no es un artefacto de pesos ni un vinculo base inmutable.
- La licencia Apache-2.0 se declara para los archivos SZL del repositorio; no implica derechos sobre pesos inexistentes.
- No se debe interpretar como modelo Nemotron ni como publicacion de NVIDIA; la referencia a Nemotron aparece solo para negar su presencia.
- La revision del 30 de septiembre de 2026 leyo texto y registros inmutables sin descargar pesos ni ejecutar inferencia; no se repitio verificacion de firmas ni pruebas de runtime.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-nemo
- Snapshot revisado: https://huggingface.co/SZLHOLDINGS/szl-nemo/tree/56c429886bf5ea98826bf99b27313626d70f01cc
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/szl-nemo/blob/56c429886bf5ea98826bf99b27313626d70f01cc/TRAINING_RECEIPT.json
- Auditoria de preparacion para promocion: https://huggingface.co/SZLHOLDINGS/szl-nemo/blob/56c429886bf5ea98826bf99b27313626d70f01cc/PROMOTION_READINESS_AUDIT.json
- Licencia: https://huggingface.co/SZLHOLDINGS/szl-nemo/blob/56c429886bf5ea98826bf99b27313626d70f01cc/LICENSE
- Repositorio fuente: https://github.com/szl-holdings/szl-nemo
- README canonico: https://github.com/szl-holdings/szl-nemo/blob/3860c3cb92cf5dee7f7f15635e878713330b219c/README.md
- Evidencia en Forge: https://github.com/szl-holdings/szl-forge/blob/2b4d7a0f69e68d60cb0f35f09c9bac837d66acdc/nemo/card/README.md
- Command Lab (Space): https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
