# Zombie9786/jinrui0-model

## Resumen

`Zombie9786/jinrui0-model` no es un modelo de lenguaje, sino un espejo (mirror) de los pesos del modelo Miai Riichi 4-player, desarrollado por nanomena para el juego de mahjong riichi. El repositorio redistribuye los pesos sin modificar bajo la licencia Miai Model License 1.0, con el aviso de copyright original conservado, y se utiliza en el juego de navegador 「人類0勝」 a través del motor de inferencia Mikiri (MIT).

El modelo está orientado exclusivamente a la toma de decisiones en partidas de mahjong riichi a cuatro jugadores. Los archivos se distribuyen divididos en partes; concatenándolas en orden se reconstruye el archivo original `riichi-4p-2612.safetensors`. El repositorio ocupa aproximadamente 0,1 GB y no incluye información sobre arquitectura, parámetros ni contexto.

Su relevancia es acotada: se trata de un artefacto de redistribución para un juego concreto, no de un modelo de propósito general. No hay datos publicados sobre rendimiento, entrenamiento ni capacidades más allá de su uso declarado en el juego mencionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se redistribuyen sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Miai Model License 1.0 (`license: other`) |
| Formato de pesos | safetensors, dividido en partes (`model.json` lista las partes y el tamano total) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la informacion disponible. El repositorio indica explicitamente que los pesos no han sido modificados, ajustados (fine-tuned), cuantizados ni destilados; se trata de una redistribucion del archivo original `riichi-4p-2612.safetensors` dividido en partes para su entrega.

No hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se emplearon tecnicas de RLHF o DPO. El unico dato funcional es que el modelo se usa para mahjong riichi a cuatro jugadores a traves del motor de inferencia Mikiri (licencia MIT).

## Capacidades

- Toma de decisiones en partidas de mahjong riichi a cuatro jugadores (unico uso declarado).
- Integracion con el motor de inferencia Mikiri (MIT) para el juego de navegador 「人類0勝」.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling, agentes ni multilingues.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Motor de IA para el juego de navegador 「人類0勝」: el modelo se carga a traves de Mikiri para decidir jugadas en partidas de mahjong riichi a cuatro jugadores, que es el uso para el que fue redistribuido.
- Reconstruccion del archivo original: concatenando las partes listadas en `model.json` en orden se obtiene `riichi-4p-2612.safetensors`, util para verificar la integridad de la redistribucion.
- Investigacion sobre motores de mahjong: sirve como referencia para estudiar el formato de pesos y la integracion con Mikiri en proyectos de mahjong riichi.
- Desarrollo de clientes alternativos: al ser un mirror con licencia propia, puede integrarse en otras aplicaciones de mahjong que respeten la Miai Model License 1.0.
- Evaluacion de licencias de redistribucion: el repositorio documenta el aviso de copyright y las condiciones de redistribucion, util como caso de estudio.
- Pruebas de carga en navegador: el tamano de 0,1 GB permite experimentar con inferencia en cliente para juegos de tablero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: motor de inferencia Mikiri (MIT), usado en el juego de navegador 「人類0勝」; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no es de proposito general: solo se documenta su uso en mahjong riichi a cuatro jugadores.
- No hay datos sobre sesgos, alucinacion ni limitaciones de contexto o idioma.
- La licencia Miai Model License 1.0 es `other`; debe revisarse `MODEL-LICENSE.txt` antes de cualquier uso comercial o redistribucion.
- El repositorio no implica el respaldo de nanomena.
- Los pesos se distribuyen en partes; es necesario concatenarlas en el orden indicado en `model.json` para reconstruir el archivo original.
- No se ha publicado informacion sobre arquitectura, parametros ni entrenamiento, lo que dificulta evaluar su comportamiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Zombie9786/jinrui0-model
- Licencia: https://huggingface.co/Zombie9786/jinrui0-model/blob/main/MODEL-LICENSE.txt
- Miai Mahjong: https://riichi.miai.moe/
- Juego 「人類0勝」: https://margin8656.github.io/mahjong-seijin-site/
