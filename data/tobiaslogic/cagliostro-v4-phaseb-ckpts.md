# TobiasLogic/cagliostro-v4-phaseB-ckpts

## Resumen

`TobiasLogic/cagliostro-v4-phaseB-ckpts` es un repositorio de checkpoints de investigación publicado por el usuario TobiasLogic bajo licencia Apache 2.0. Se etiqueta como "small-language-model" y "research-checkpoints", lo que indica que se trata de artefactos intermedios de un proceso de entrenamiento o experimentación, no de un modelo final pulido para producción. El repositorio ocupa 129,8 GB, un tamaño que sugiere múltiples checkpoints acumulados o pesos en precisión completa, aunque no se especifica su desglose.

La relevancia de esta ficha es limitada por la ausencia casi total de documentación técnica: no hay model card descriptiva, pipeline declarado, idiomas soportados ni datos de arquitectura o entrenamiento. El acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face, lo que añade una barrera adicional para su evaluación. Aun así, se documenta lo disponible para que desarrolladores e investigadores puedan decidir si merece la pena solicitar acceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 129,8 GB; probablemente safetensors, sin confirmar) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo en la información disponible. La etiqueta "small-language-model" sugiere un transformer de tamaño reducido, pero no se confirma ni el número de parámetros, ni si emplea técnicas como MoE, atención lineal o arquitecturas híbridas. Tampoco hay datos sobre el corpus de entrenamiento, el número de tokens procesados ni si se aplicaron fases de ajuste como SFT, RLHF o DPO.

El nombre "phaseB" y la etiqueta "research-checkpoints" apuntan a que estos pesos corresponden a una fase intermedia de un experimento, posiblemente dentro de una secuencia de entrenamiento por etapas. El tamaño del repositorio (129,8 GB) es compatible con varios checkpoints guardados en paralelo o con pesos en fp32, pero no hay desglose de archivos que lo verifique.

## Capacidades

- No se han documentado capacidades específicas en la información disponible.
- No hay confirmación de soporte de tool calling, function calling ni modo agente.
- No hay confirmación de capacidades multilingües ni de idiomas soportados.
- No hay confirmación de razonamiento multi-paso, modo thinking, visión, audio ni otras modalidades.
- Al tratarse de checkpoints de investigación, es probable que no estén alineados ni optimizados para uso conversacional, pero esto no está confirmado.

## Casos de uso

- Investigación sobre dinámicas de entrenamiento: el repositorio permite inspeccionar checkpoints intermedios de una fase "phaseB" para estudiar cómo evolucionan las representaciones o la pérdida a lo largo del entrenamiento.
- Reproducibilidad experimental: investigadores que colaboren con el autor pueden comparar sus propios checkpoints con estos artefactos bajo la misma licencia Apache 2.0.
- Análisis de escalado y precisión: con 129,8 GB de pesos, es posible estudiar el impacto de distintas precisiones numéricas si los archivos incluyen varias versiones.
- Fine-tuning posterior: si los checkpoints son compatibles con frameworks estándar (no confirmado), podrían servir como punto de partida para ajustes específicos en dominios concretos.
- Evaluación comparativa de checkpoints: útil para trazar curvas de aprendizaje entre fases del mismo experimento.
- Auditoría de artefactos de investigación: permite verificar qué se publica y bajo qué condiciones en repositorios gated, como ejercicio de transparencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no conocerse el número de parámetros ni el formato de pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable con los datos actuales; el tamaño del repositorio (129,8 GB) sugiere que, si corresponde a un único modelo en fp32, haría falta hardware de clase servidor (A100/H100), pero esto es especulativo.
- Opciones de despliegue: no disponibles. No hay confirmación de compatibilidad con vLLM, llama.cpp, Ollama, TGI ni otros motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. Al no conocerse el tamaño, la arquitectura ni el propósito concreto del modelo, no es posible identificar alternativas comparables de forma rigurosa.

## Limitaciones y advertencias

- Ausencia de model card: no hay información sobre sesgos, datos de entrenamiento ni evaluación, lo que impide valorar riesgos de alucinación o sesgo.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar, lo que limita la reproducibilidad inmediata.
- Etiqueta "research-checkpoints": sugiere que no es un modelo final; no debería usarse en producción sin validación exhaustiva.
- Licencia Apache 2.0: permite uso comercial con atribución, pero al no haber documentación sobre el origen de los datos de entrenamiento, el cumplimiento en materia de derechos de autor no puede verificarse.
- Sin idiomas declarados: no se puede asumir soporte multilingüe ni calidad en castellano.
- Tamaño del repositorio (129,8 GB) sin desglose: dificulta planificar el almacenamiento y la descarga.
- Fecha de creación futura (2026-10-08) y actualización posterior (2026-12-19): conviene verificar la integridad y procedencia de los artefactos antes de confiar en ellos.
- Cero descargas registradas: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TobiasLogic/cagliostro-v4-phaseB-ckpts
