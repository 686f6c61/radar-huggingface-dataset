# yyuanuw/PEAR-LIBERO-objrel-L48-F32k-s1234r-epoch3

## Resumen

PEAR-LIBERO-objrel-L48-F32k-s1234r-epoch3 es un checkpoint de investigacion (exportacion a Hugging Face) del run `objrelfail32k_s1234r`, en la epoca 3, publicado por el usuario `yyuanuw`. Se trata de una politica PEAR sobre la base Qwen 3.5 (etiqueta `qwen3_5` en el Hub) afinada con perdidas de prediccion de observacion y rejection sampling, orientada al benchmark LIBERO, un conjunto de tareas de manipulacion robotica. No es un modelo conversacional generalista, sino un artefacto para evaluar comportamiento de politica en entornos simulados.

El checkpoint ocupa 54,7 GB en el repositorio y sus metadatos del Hub declaran 27.356.728.560 parametros en los pesos completos (unos 27,36 mil millones), con formato safetensors y solo pesos, sin estado del optimizador. El nombre codifica la configuracion: 48 capas, ventana de 32k y semilla 1234r. La model card indica que debe evaluarse con el arnes PEAR a bajo esfuerzo de razonamiento sobre LIBERO-Plus/PRO (ext3500_p3k).

Su relevancia es limitada y muy especifica: sirve como referencia reproducible para investigacion en aprendizaje por refuerzo y rejection sampling aplicado a politicas de robotica con modelos de lenguaje de gran escala. No tiene descargas, no tiene likes y no declara licencia ni idiomas soportados, por lo que no es apto para despliegue en produccion sin un analisis adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen 3.5 (etiqueta `qwen3_5`), 48 capas segun nombre del checkpoint |
| Parametros totales | 27.356.728.560 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32k (inferido de `F32k` en el nombre; no confirmado en model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (solo pesos, sin estado de optimizador) |

## Arquitectura y entrenamiento

La model card identifica el modelo como una politica PEAR sobre una base Qwen 3.5 con 48 capas, entrenada durante tres epocas en el run `objrelfail32k_s1234r`. El afinado combina perdidas de prediccion de observacion con rejection sampling, una tecnica que descarta trayectorias de baja calidad durante el bucle de entrenamiento para reforzar las acciones correctas en tareas de manipulacion del benchmark LIBERO. El sufijo `objrel` sugiere una variante centrada en relaciones objeto-robot, aunque la model card no lo explicita.

No se publican detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones adicionales como decodificacion especulativa o atencion lineal. El checkpoint contiene exclusivamente pesos y no incluye estado del optimizador, lo que indica que es un artefacto de evaluacion y no de reanudacion del entrenamiento.

## Capacidades

- Generacion de acciones de politica para entornos robotica simulada del benchmark LIBERO.
- Razonamiento de bajo esfuerzo, segun la recomendacion explicita de evaluar con el arnes PEAR en modo low reasoning effort.
- Aprendizaje por rejection sampling aplicado a trayectorias de manipulacion.
- Perdidas auxiliares de prediccion de observacion integradas en el entrenamiento.
- Soporte de tool calling y function calling: no disponible.
- Capacidades de agentes en produccion: no disponible.
- Soporte multilingue: no disponible.
- Vision, audio ni modo thinking: no disponible; no se mencionan en la model card.

## Casos de uso

- Evaluacion de investigacion en LIBERO-Plus/PRO: el modelo esta pensado para ejecutarse con el arnes PEAR sobre la configuracion `ext3500_p3k`, sirviendo como punto de comparacion reproducible frente a otros checkpoints del mismo run.
- Ablacion de perdidas de prediccion de observacion: el sufijo `objrel` y el esquema de perdidas permiten aislar el efecto de esta componente frente a runs sin ella.
- Estudio de rejection sampling en politicas de manipulacion: la epoca 3 del run `s1234r` ofrece un snapshot intermedio para analizar la curva de aprendizaje.
- Reproduccion de experimentos academicos: al contener solo pesos y declararse research checkpoint, permite verificar resultados sin necesidad de reentrenar.
- Analisis de escalado de base Qwen 3.5 de 27B en tareas de robotica: util para comparar con bases de menor tamano bajo el mismo protocolo.
- Punto de partida para fine-tuning posterior: el formato safetensors con 48 capas y contexto de 32k puede reutilizarse como inicializacion en nuevos experimentos de politica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo recomienda evaluar con el arnes PEAR a bajo esfuerzo de razonamiento sobre LIBERO-Plus/PRO (configuracion `ext3500_p3k`), sin reportar metricas concretas.

## Requisitos de hardware

- VRAM estimada en precision completa (bf16/fp16): en torno a 55 GB, coherente con el tamano del repositorio de 54,7 GB.
- VRAM estimada con cuantizacion a 8 bits: aproximadamente 27-30 GB; a 4 bits: aproximadamente 14-17 GB. Son estimaciones orientativas, no publicadas por el autor.
- GPU recomendadas para precision completa: A100 80 GB, H100 80 GB o H200.
- GPU de consumo: en cuantizacion a 4 bits podria caber en una RTX 4090 de 24 GB, aunque es una estimacion no confirmada por el autor.
- Opciones de despliegue: no se indica ninguna en la model card; el modelo se evalúa con el arnes PEAR, no con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: no se han identificado checkpoints comparables de PEAR o LIBERO en la informacion proporcionada, ni el autor aporta referencias a otros modelos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un checkpoint de investigacion sin model card detallada, no se documentan analisis de sesgo.
- Riesgo de alucinacion: no evaluado para este artefacto; no hay metricas de fidelidad ni de comportamiento fuera de LIBERO.
- Limitaciones de contexto o idioma: no se declara soporte multilingue; el uso previsto es la evaluacion en LIBERO-Plus/PRO, no generacion de texto general.
- Licencia no declarada: al no haber licencia, no puede asumirse un uso comercial permitido.
- Uso en produccion desaconsejado: la model card lo define como research checkpoint y requiere un arnes especifico (PEAR) a bajo esfuerzo de razonamiento.
- Solo pesos: no incluye estado del optimizador ni configuracion de entrenamiento, lo que dificulta reproducir el run completo.
- Descargas y likes nulos: el modelo no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-objrel-L48-F32k-s1234r-epoch3
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
