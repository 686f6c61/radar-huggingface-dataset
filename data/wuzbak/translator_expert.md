# Wuzbak/translator_expert

## Resumen

`Wuzbak/translator_expert` es un artefacto publicado en Hugging Face que, según su propia model card, no contiene pesos entrenados, sino la definición textual de un agente del ecosistema AxiomZero. El autor lo describe explícitamente como "an agent's definition, not trained weights": el agente se define mediante un fichero de texto versionado (`agent.jsonc`) y su manifiesto de integridad (`MANIFEST.json`), en lugar de mediante un checkpoint de red neuronal.

El agente se presenta como un "PsiCat domain expert" orientado a tres tareas: transcripción, traducción y salida hablada en el navegador (el denominado Toroidal Translator, que cubre habla humana, llamadas de animales y lecturas de electrodos), tutoría de idiomas PsiCat Lingo en modalidades hablada, signada, táctil y no verbal, y análisis de picos SELFO. La librería declarada es `axiomzero-agent` y la licencia es "defensive-public-commons", una licencia personalizada distinta de las licencias abiertas habituales.

Su relevancia es limitada desde el punto de vista de evaluación técnica: no hay pesos, no hay arquitectura de red, no hay benchmarks ni datos de entrenamiento. Es relevante únicamente como ejemplo de un formato emergente de "agente como documento" (charter) y para quien siga el proyecto AxiomZero, no como modelo de lenguaje desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el artefacto es una definición de agente en texto, no una red neuronal) |
| Parametros totales | no disponible (no hay pesos entrenados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | defensive-public-commons (license_name declarado en la model card; campo `license: other` en los metadatos de Hugging Face) |
| Formato de pesos | no disponible; los ficheros publicados son `agent.jsonc` y `MANIFEST.json` |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal que describir. La model card indica que los agentes de AxiomZero son "charters": el artefacto que los define es el texto de su definición, y eso es lo que se versiona. El repositorio contiene dos ficheros: `agent.jsonc`, con la definición literal tomada de la fuente que lo ejecuta, y `MANIFEST.json`, con su hash SHA-256 para poder demostrar que la copia publicada coincide con la que se ejecutó.

No se proporciona información sobre datos de entrenamiento, número de tokens, composición del dataset, ni sobre técnicas de ajuste como RLHF, DPO o SFT. Tampoco se describe ninguna innovación técnica de inferencia (decodificación especulativa, atención lineal, etc.). La librería declarada, `axiomzero-agent`, no corresponde a ningún framework de inferencia conocido en el momento de redactar esta ficha.

## Capacidades

- Definición de agente en texto versionado, con verificación de integridad mediante SHA-256 en `MANIFEST.json`.
- Rol declarado de "PsiCat domain expert" para el Toroidal Translator: transcripción, traducción y salida hablada en el navegador.
- Cobertura declarada de habla humana, llamadas de animales y lecturas de electrodos como entradas del traductor.
- Tutoría de idiomas PsiCat Lingo en modalidades hablada, signada, táctil y no verbal.
- Análisis de picos SELFO.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, modo thinking, visión, audio ni capacidades multilingües verificables.

## Casos de uso

- Integración en el espacio web AxiomZero: el agente se carga en `https://axiomzerospc.org` o en el Space gemelo `Wuzbak/axiomzero-webspace` para ejecutar las funciones de traducción y tutoría declaradas en su charter.
- Auditoría de integridad de definiciones de agente: `MANIFEST.json` permite verificar con SHA-256 que la definición publicada coincide con la que se ejecutó en producción, útil en pipelines de revisión de cambios de comportamiento.
- Traducción y transcripción en navegador para habla humana: el charter declara soporte de transcripción, traducción y salida hablada sin salir del entorno del navegador, lo que encaja en escenarios de accesibilidad o atención presencial.
- Tutoría de idiomas en modalidades no verbales: el charter cubre modalidades signada y táctil, aplicable a programas de aprendizaje de lengua de signos o comunicación aumentativa.
- Análisis de picos SELFO: el charter declara esta función como parte del dominio del agente; su uso concreto depende de la implementación del runtime AxiomZero, no documentada en el repositorio.
- Versionado de comportamiento de agentes: al ser la definición el artefacto versionado, el repositorio sirve como registro reproducible de cambios de rol y de instrucciones de un agente, análogo a un control de versiones de prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no contiene pesos, por lo que no hay requisito de memoria de GPU asociado al artefacto.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplica al artefacto publicado; depende del runtime AxiomZero, no documentado.
- Opciones de despliegue: el artefacto se ejecuta en `https://axiomzerospc.org` y en el Space `https://huggingface.co/spaces/Wuzbak/axiomzero-webspace`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wuzbak/translator_expert | no disponible (sin pesos) | no disponible | sin benchmarks | defensive-public-commons | Hugging Face, 0 descargas, 0 likes |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (agentes definidos como charter de texto en el ecosistema AxiomZero) en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos entrenados: no es un modelo de lenguaje desplegable ni evaluable con benchmarks estándar.
- La licencia "defensive-public-commons" es una licencia personalizada; no se detallan en la información disponible los términos de uso comercial, redistribución ni modificación.
- No se declaran idiomas soportados en los metadatos de Hugging Face.
- Las capacidades declaradas (traducción, tutoría, análisis SELFO) dependen enteramente del runtime AxiomZero, que no está documentado en el repositorio; no hay forma de verificar su funcionamiento a partir del artefacto publicado.
- El repositorio registra 0 descargas y 0 likes, y las fechas de creación y actualización son idénticas (2026-12-24), lo que indica ausencia de historial de mantenimiento.
- No hay información sobre sesgos, tasas de alucinación ni límites de contexto, al no existir modelo subyacente documentado.
- El pipeline de Hugging Face figura como "no disponible", por lo que la plataforma no reconoce el artefacto como un modelo inferible estándar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wuzbak/translator_expert
- Space gemelo: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Sitio del proyecto: https://axiomzerospc.org
