# Thox-ai/thox-nova-12b-agent-facts-dpo-lora

## Resumen

thox-nova-12b-agent-facts-dpo-lora es un adaptador LoRA de tipo PEFT desarrollado por Thox-ai sobre el modelo base google/gemma-4-12b-it. Se trata de un ajuste fino orientado a alinear el comportamiento del modelo en el ambito de "hechos de empresa" (THOX-facts) del agente Nova de Thox-ai, mediante entrenamiento DPO (Direct Preference Optimization). El adaptador tiene rango r=16 y alpha=32, y se distribuye en formato safetensors con un tamano de repositorio de aproximadamente 0,4 GB.

El modelo no esta destinado a publicacion ni promocion: la propia model card lo marca como "internal only" y senala que no supera el control de calidad de hechos corporativos de THOX ("fails the THOX company-facts gate"). Aunque el repositorio es publico en Hugging Face Hub, la etiqueta "not-for-release" y las notas de visibilidad indican que su estado previsto era interno. Su relevancia es limitada fuera del contexto de Thox-ai; se trata de un artefacto de investigacion interna mas que de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only (gemma-4-12b-it) |
| Parametros totales | No disponible (adaptador de 0,4 GB; el modelo base tiene 12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (adaptador en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | Ingles (en) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 acoplado al modelo base google/gemma-4-12b-it, un transformer decoder-only de 12.000 millones de parametros. El adaptador se entrena mediante DPO (Direct Preference Optimization) sobre un conjunto de datos denominado "THOX-facts" orientado al agente Nova. La libreria declarada es peft y el pipeline es text-generation.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, hiperparametros de DPO ni detalles de la arquitectura interna del modelo base mas alla de su identificador. La model card indica que el adaptador falla el control de calidad de hechos corporativos de THOX, lo que sugiere que el ajuste no ha alcanzado los objetivos de fidelidad factual previstos.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base gemma-4-12b-it.
- Ajuste especifico para el dominio de hechos corporativos de THOX (agente Nova), aunque la model card indica que no supera el control de calidad correspondiente.
- Capacidades de tool calling, agentes, razonamiento multi-paso o vision: no disponibles de forma explicita en la informacion proporcionada; dependen del modelo base.
- Capacidades multilingues: solo se declara ingles.
- No se documentan modos especiales (thinking, vision, audio) en la informacion disponible.

## Casos de uso

- Evaluacion interna de alineacion factual: el adaptador puede cargarse con PEFT sobre gemma-4-12b-it para medir el efecto de DPO en la fidelidad a hechos corporativos de THOX, comparando respuestas antes y despues del ajuste.
- Investigacion en DPO aplicado a dominios corporativos: sirve como referencia reproducible de un ajuste LoRA r=16/alpha=32 para estudiar como afecta el entrenamiento por preferencias a la precision factual.
- Prototipado de agentes conversacionales internos: en un entorno controlado de Thox-ai, puede integrarse en el agente Nova para pruebas de conversacion en ingles con contexto de empresa.
- Analisis de fallos de alineacion: dado que el adaptador no supera el control de calidad, es util como caso de estudio de regresiones factuales introducidas por DPO.
- Base para iteraciones posteriores de ajuste: puede servir como punto de partida para nuevos ciclos de DPO o RLHF con datasets corregidos de THOX-facts.
- Experimentacion academica con adaptadores PEFT: por su tamano reducido (0,4 GB) y su licencia gemma, es adecuado para reproducir experimentos de carga y evaluacion de LoRA sobre modelos de 12B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,4 GB en disco; el requisito real de VRAM lo determina el modelo base gemma-4-12b-it.
- Para el modelo base de 12B en precision completa (fp16/bf16) se estiman del orden de 24-28 GB de VRAM; no se dispone de cifras oficiales en la informacion proporcionada.
- GPU recomendadas: no disponibles de forma explicita; por tamano del base, encajan A100 40GB, H100, L40S o configuraciones multi-GPU consumer.
- Cabe en GPU consumer solo con cuantizacion agresiva del modelo base (por ejemplo, 4 bits en RTX 3090/4090 de 24 GB); no se documentan cuantizaciones soportadas para el adaptador.
- Opciones de despliegue: carga mediante peft + transformers (segun el ejemplo de la model card); vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thox-nova-12b-agent-facts-dpo-lora | Adaptador LoRA sobre base 12B | No disponible | Sin benchmarks publicados; falla el control de calidad THOX | gemma | Publico en HF Hub, marcado not-for-release |
| google/gemma-4-12b-it (base) | 12B | No disponible | No disponible en esta ficha | gemma | Publico en HF Hub |
| Otros adaptadores LoRA sobre gemma-4-12b-it | Variable | No disponible | No disponible | gemma (heredada) | No disponible |

## Limitaciones y advertencias

- La model card indica explicitamente que el adaptador falla el control de calidad de hechos corporativos de THOX y que no debe publicarse ni promocionarse; su uso en produccion no esta respaldado.
- Estado "not-for-release": aunque el repositorio es publico, su proposito original era interno.
- Solo soporta ingles; no se declara cobertura multilingue.
- Riesgo de alucinacion: al tratarse de un ajuste DPO sobre hechos corporativos que no supera el control de calidad, la fidelidad factual puede ser inferior a la esperada.
- Licencia gemma: el uso comercial y la redistribucion estan sujetos a los terminos de la licencia Gemma de Google, que imponen restricciones y obligaciones de uso aceptable.
- No se dispone de informacion sobre sesgos, longitud de contexto efectiva ni cuantizaciones validadas.
- Dependencia total del modelo base google/gemma-4-12b-it: cualquier limitacion de este (contexto, idiomas, seguridad) se hereda.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/thox-nova-12b-agent-facts-dpo-lora
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Documentacion de Thox: https://docs.thox.ai
